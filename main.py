# Collecting and Displaying Data
from pyscript import display, document

def collecting_data(e):
    document.getElementById('Output').innerHTML = ""
    first= document.getElementById("First").value
    last = document.getElementById("Last").value
    sci = float(document.getElementById("Science").value)
    eng= float(document.getElementById("English").value)
    fil = float(document.getElementById("Filipino").value)
    math = float(document.getElementById("Math").value)
    ict = float(document.getElementById("Computer").value)
    pe = float(document.getElementById("PhysHealth").value)


    display(f'NAME: {first} {last}')
    display(f'SCIENCE:{sci}') 
    display(f'ENGLISH:{eng}') 
    display(f'FILIPINO:{fil}') 
    display(f'MATH:{math}') 
    display(f'ICT:{ict}') 
    display(f'PE:{pe}') 

    display(f'Your General Weighted Average is: {(sci + eng + fil + math + ict + pe) / 6}') 

    

#from pyscript import document
clubs = {
    "Basketball Varsity": {
        'Description':'Learn and improve your agility, strength, and teamwork',
        'Location':'OBMC Quadrangle',
        'Club Moderator':'Mr. Bjorn Amargo',
        'Number of Members': '30'
    },
    "Volleyball Varsity": {
        'Description':'Learn and improve your agility, strength, and teamwork',
        'Location':'OBMC Quadrangle',
        'Club Moderator':'Mr. Mark Gervacio',
        'Number of Members': '30'
    },

    "Dance Club": {
        'Description':'Be creative and show passion',
        'Location':'Gym Room',
        'Club Moderator':'Mr. Akihiro Marutani',
        'Number of Members': '13'
    },
    "Social Sciences Club": {
        'Description':'Learn history',
        'Location':'7th Floor',
        'Club Moderator':'Ms. Neena Libramonte',
        'Number of Members': '19'
}
}

def show_info(event=None):
    selected = document.querySelector("#club-select").value
    info = clubs.get(selected, {})
    lines = [f"Club Name: {selected}"]
    for key, value in info.items():
        lines.append(f"{key}: {value}")
    document.querySelector("#club-info").innerText = "\n".join(lines)

