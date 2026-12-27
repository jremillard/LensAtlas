"""US12468119B2/embodiment-4: miniature camera lens, 5 elements, 2.88 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.88 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.1189, 0.793, (1.545, 56.1)),
    (8.2649, 0.151, None),
    (INF, 0.085, None),
    (2.9959, 0.231, (1.686, 18.4)),  # 5
    (3.0642, 0.241, None),
    (-4.1751, 0.546, (1.544, 56)),
    (11.4929, 0.093, None),
    (1.3439, 0.425, (1.562, 44.6)),
    (1.5929, 0.138, None),  # 10
    (0.5981, 0.439, (1.544, 56)),
    (0.61, 0.17, None),
    (INF, 0.43, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.27, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (2.17292, -4.582487336e-02, -6.362588978e-02, 2.861629612e-01, -1.250095139e+00, 2.355456483e+00, -1.676795834e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (48.0608, -1.501596275e-01, -9.475539277e-02, 5.986162235e-01, -2.866023202e+00, 6.414242888e+00, -7.208345138e+00, 3.342230933e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (6.6435, -2.127870103e-01, -4.438410122e-01, 6.638704605e-01, -1.249146291e+00, 7.238211138e-01, 2.002229345e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.7528, 1.249101517e-02, -7.171493308e-01, 2.178394852e+00, -5.225248489e+00, 8.536698746e+00, -8.674940224e+00, 4.844440982e+00, -1.115197951e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-4.95014, 1.034118053e-01, -6.44566805e-01, 2.118730228e+00, -4.279732465e+00, 6.017117439e+00, -5.086185791e+00, 1.616915838e+00, 8.049905781e-01, -7.832817406e-01, 1.735078319e-01, 0.0, 0.0, 0.0, 0.0),
    8: (-98.1981, -3.605114635e-01, -1.502565333e-01, 5.177374804e-01, -1.934231473e+00, 7.116284923e+00, -1.434906571e+01, 1.642243071e+01, -1.077173663e+01, 3.778989173e+00, -5.498380586e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-6.10606, -1.288251828e-01, 1.39278714e+00, -5.550775791e+00, 1.315178343e+01, -2.226615025e+01, 2.869065264e+01, -2.852460196e+01, 2.134424663e+01, -1.152622004e+01, 4.275103286e+00, -1.019688153e+00, 1.395312044e-01, -8.264884109e-03, 0.0),
    10: (-53.6203, -1.333236614e+00, 6.950025475e+00, -1.954193837e+01, 3.58520122e+01, -4.518252569e+01, 4.001116766e+01, -2.5231304e+01, 1.137000405e+01, -3.629758516e+00, 8.006314146e-01, -1.158942386e-01, 9.893930855e-03, -3.771110498e-04, 0.0),
    11: (-4.01192, -1.438230429e+00, 3.699311388e+00, -8.729303651e+00, 1.535331475e+01, -1.844104665e+01, 1.528076361e+01, -8.946376624e+00, 3.762943058e+00, -1.143318285e+00, 2.490673212e-01, -3.796796219e-02, 3.847984833e-03, -2.330002631e-04, 6.379391167e-06),
    12: (-2.34542, -7.723659438e-01, 1.36362156e+00, -1.93439393e+00, 2.192369849e+00, -1.885290032e+00, 1.197211952e+00, -5.575276752e-01, 1.901758971e-01, -4.731167153e-02, 8.473832524e-03, -1.063061626e-03, 8.858437923e-05, -4.401402732e-06, 9.862628581e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468119B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
