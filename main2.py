from pyscript import document

def calculate(event):
    fname = document.getElementById("fname").value
    lname = document.getElementById("lname").value

    sci = float(document.getElementById("sci").value)
    math = float(document.getElementById("math").value)
    fil = float(document.getElementById("fil").value)
    eng = float(document.getElementById("eng").value)
    ict = float(document.getElementById("ict").value)
    pe = float(document.getElementById("pe").value)

    gwa = (sci + math + fil + eng + ict + pe) / 6

    message = f"""
        <b>Student:</b> {fname} {lname}<br><br>
        <b>List of Grades:</b><br>
        Science: {sci}<br>
        Math: {math}<br>
        English: {eng}<br>
        Filipino: {fil}<br>
        ICT: {ict}<br>
        PE: {pe}<br><br>
        <b>Your General Weighted Average:</b> {gwa:.2f}
    """

    document.getElementById("output").innerHTML = message