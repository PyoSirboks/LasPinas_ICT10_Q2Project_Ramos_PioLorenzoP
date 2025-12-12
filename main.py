from pyscript import document

def read_more(event):
    message = f"""
    The National University of Singapore (NUS) is one of the most prestigious universities in the world
    ranking in at 8th in the world. The National University of Singapore is a national public research university in Singapore. It was officially established in 1980 through the government-directed merger of the public University of Singapore and the private Nanyang University.
    """

    document.getElementById("td1").innerHTML = message