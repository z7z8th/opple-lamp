import re
import pcbnew

def change_zone_pad_connection(zone_net_name_pattern, new_connection_type):
    """
    Changes the pad connection type for a specific filled zone on the board.

    :param zone_net_name: The net name of the target zone (e.g., "GND").
    :param new_connection_type: The desired connection type. Use pcbnew constants:
                                pcbnew.ZONE_CONNECTION_THERMAL_RELIEF
                                pcbnew.ZONE_CONNECTION_SOLID
                                pcbnew.ZONE_CONNECTION_NONE
    """
    board = pcbnew.GetBoard() # Get the active board instance
    if not board:
        print("Error: Could not get active board. Is a PCB file open?")
        return

    found_zone = False
    # Iterate through all zones on the board
    for zone in board.Zones():
        zone_net_name = zone.GetNetname()
        #if zone.GetNetname() == zone_net_name:
        if zone_net_name_pattern.match(zone_net_name):
            found_zone = True
            print(f"Found zone with net name: {zone_net_name}")
            
            # Change the pad connection property
            zone.SetPadConnection(new_connection_type)
            print(f"Changed pad connection to {new_connection_type} for zone on net {zone_net_name}")

    if not found_zone:
        print(f"Warning: No zone found with net name '{zone_net_name_pattern}'")

    # After modifying zone properties, you must re-fill the zones for changes to take effect
    # The 'b' hotkey does this in the GUI. In scripting, use the Refill() method.
    filler = pcbnew.ZONE_FILLER(board)
    filler.Fill(board.Zones())
    # board.Refresh() # Refresh the view
    pcbnew.Refresh() # Ensures GUI updates
    # The Refill() method may be necessary in some KiCad versions, but typically Refresh() handles it.



# Example usage:
# Change the "GND" net zone to have solid connections
pattern = re.compile(r'^.*', re.IGNORECASE)
change_zone_pad_connection(pattern, pcbnew.ZONE_CONNECTION_FULL)

'''
How to Use the Script

    Open your PCB layout in the KiCad PCB editor.
    Open the Scripting Console from the top menu: Tools -> Scripting Console.
    Paste the script into the console.
    Modify the zone_net_name (e.g., "GND") and the new_connection_type constant as needed.
    Press Enter to execute the script.
    The zone(s) will be updated, and the changes should be visible immediately after the refresh. If not, pressing the B hotkey (Refill all zones) in the PCB editor GUI will apply the changes. 
'''

'''
exec(open("./scripts/filled-zone-modify.py").read())
'''