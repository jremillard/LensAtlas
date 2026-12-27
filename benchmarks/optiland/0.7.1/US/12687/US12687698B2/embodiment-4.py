"""US12687698B2/embodiment-4: miniature camera lens, 8 elements, 0.92 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 0.92 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.8482, 0.8, (1.729, 54.7)),  # 1
    (3.9233, 1.912, None),
    (-3.7535, 0.664, (1.544, 56)),
    (3.4278, 2.172, None),
    (-3.1573, 0.609, (1.544, 56)),  # 5
    (9.5638, 0.0, None),
    (INF, 0.078, None),
    (3.3731, 1.061, (1.693, 53.2)),
    (-2.9315, 1.016, None),
    (INF, -0.075, None),  # 10: stop
    (2.287, 0.695, (1.669, 19.5)),
    (1.1056, 0.03, (1.485, 53.2)),
    (0.8044, 1.327, (1.544, 56)),
    (-1.1221, -0.27, None),
    (INF, 0.32, None),  # 15
    (-2.3075, 0.38, (1.669, 19.5)),
    (5.7782, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.569, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    3: (-47.8164, 4.66602e-02, -1.13999e-02, 1.78711e-03, -1.89273e-04, 1.26553e-05, -4.75573e-07, 7.67077e-09, 0.0),
    4: (0.583635, 1.52113e-01, -9.63866e-02, 9.26464e-02, -5.99971e-02, 2.26565e-02, -4.51129e-03, 3.56973e-04, 0.0),
    5: (0.932138, -8.64361e-02, 6.03628e-02, -3.2806e-02, 1.37684e-02, -3.04012e-03, 2.70958e-04, -1.54058e-06, 0.0),
    6: (23.9758, -1.0984e-01, 5.15119e-02, -3.22976e-02, 2.17137e-02, -8.97594e-03, 2.10725e-03, -2.05423e-04, 0.0),
    8: (-2.72234, 1.44288e-03, -6.37396e-03, 3.87494e-03, -6.06788e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 6.33095e-02, -1.73897e-02, 1.73415e-03, 3.3999e-05, 0.0, 0.0, 0.0, 0.0),
    11: (-5.68119, 1.31663e-01, -8.67959e-02, 1.08825e-01, -1.69648e-01, 1.6429e-01, -7.67662e-02, 0.0, 0.0),
    12: (0.163732, 4.51088e-02, 1.56726e-01, -7.94628e-01, 1.53663e+00, -1.33143e+00, 2.13284e-01, 0.0, 0.0),
    13: (-3.67103, 2.53754e-01, -2.17408e-01, -9.25269e-01, 4.61073e+00, -5.64235e+00, 2.10131e+00, 0.0, 0.0),
    14: (-6.15375, 3.27297e-01, -2.24757e+00, 6.20643e+00, -9.63933e+00, 8.76018e+00, -4.35397e+00, 9.21657e-01, 0.0),
    16: (0.87088, 5.77308e-01, -2.94383e+00, 7.75438e+00, -1.32565e+01, 1.53836e+01, -1.19002e+01, 5.54798e+00, -1.18215e+00),
    17: (-32.8059, -1.62369e-02, -3.11064e-01, 6.89452e-01, -8.52931e-01, 6.72764e-01, -3.36621e-01, 9.65235e-02, -1.20512e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13, 8: 16}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12687698B2/embodiment-4")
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
