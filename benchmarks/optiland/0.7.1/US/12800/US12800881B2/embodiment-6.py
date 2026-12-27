"""US12800881B2/embodiment-6: wide-angle lens, 6 elements, 3.19 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.19 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-5.0837, 1.093, (1.551, 44.6)),  # 1
    (110.3607, 2.377, None),
    (INF, 0.162, None),  # 3: stop
    (-45.4545, 0.882, (1.526, 56)),
    (-4.4205, 0.05, None),  # 5
    (-8.6495, 0.4, (1.664, 16.3)),
    (33.3041, 0.221, None),
    (8.7836, 3.2, (1.553, 37.4)),
    (-24.3902, 0.102, None),
    (14.6007, 1.522, (1.526, 56)),  # 10
    (-2.626, -1.768, None),
    (INF, 1.818, None),
    (2.2687, 0.87, (1.664, 16.3)),
    (1.4344, 2.553, None),
    (INF, 0.4, (1.508, 64.2)),  # 15
    (INF, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.32351, 2.54854e-02, -3.52137e-03, 4.43371e-04, -3.9252e-05, 2.2724e-06, -7.59769e-08, 1.11755e-09),
    2: (-90.0, 2.74265e-02, -1.81935e-03, -5.3375e-05, 7.29974e-05, -7.85699e-06, 2.17878e-07, 0.0),
    4: (90.0, -4.69128e-03, -3.50705e-03, 1.32719e-03, -1.18887e-03, 0.0, 0.0, 0.0),
    5: (2.04842, -4.68351e-02, 1.8752e-02, -6.48429e-03, 2.7489e-04, 4.67815e-05, 0.0, 0.0),
    6: (0.0255537, -5.73406e-02, 1.81247e-02, -2.60612e-03, -1.01747e-03, 3.10937e-04, 0.0, 0.0),
    7: (74.6499, -3.47286e-02, 1.08814e-02, -1.12424e-03, -2.65958e-05, 8.27487e-06, 0.0, 0.0),
    8: (3.63058, -2.33502e-02, 5.94936e-03, -7.04417e-04, 4.34198e-05, -1.16297e-06, 0.0, 0.0),
    9: (-90.0, -9.41776e-02, 3.54103e-02, -8.47747e-03, 1.29533e-03, -1.24367e-04, 6.82406e-06, -1.60225e-07),
    10: (8.80339, -8.54432e-02, 3.33862e-02, -7.5963e-03, 1.08114e-03, -9.6494e-05, 4.85147e-06, -1.02563e-07),
    11: (-0.524353, 3.14457e-02, -8.57175e-03, 2.00804e-03, -2.96246e-04, 2.58481e-05, -1.24544e-06, 2.61914e-08),
    13: (-1.72573, -4.82213e-03, -6.61026e-04, 2.80072e-05, 9.97294e-06, -2.71692e-06, 2.5563e-07, -8.1931e-09),
    14: (-2.85842, 1.01592e-02, -3.6817e-03, 5.4434e-04, -5.39541e-05, 3.45832e-06, -1.2865e-07, 2.04514e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 13}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800881B2/embodiment-6")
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
