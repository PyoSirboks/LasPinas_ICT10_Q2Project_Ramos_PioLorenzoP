from pyscript import document

def robot(event):
    message = f"""
    Robotics Club
    Description: Build and design robots<br>
    Meeting time and place: Every Friday 9-11 AM, Robotics Lab<br>
    Advisor: Mr. Nichol Gabriel B. Gabuya<br>
    Current Number of Members: 61<br>
    Category: Robotical
    """

    document.getElementById("p").innerHTML = message

def cook(event):
    message = f"""
    Cooking Club
    Description: Cook and experiment with food<br>
    Meeting time and place: Every Wednesday 9-11 AM, Cooking Lab<br>
    Advisor: Mr. Teddy John Hablado<br>
    Current Number of Members: 56<br>
    Category: Cookery
    """

    document.getElementById("p").innerHTML = message

def art(event):
    message = f"""
    Art Club
    Description: Create and discuss art with other enthusiasts<br>
    Meeting time and place: Every Monday 9-11 AM, Arts Lab<br>
    Advisor: Mr. John Israel Tare<br>
    Current Number of Members: 48<br>
    Category: Artistic
    """

    document.getElementById("p").innerHTML = message