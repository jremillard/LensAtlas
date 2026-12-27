"""US12078787B2/embodiment-1: telephoto lens, 5 elements, 22.71 mm, f/3.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 22.71 / 3.06

ROWS = [  # radius, thickness, (index, Abbe number)
    (8.703, 2.231, (1.545, 56.1)),  # 1
    (-95.402, 0.08, None),
    (78.004, 2.457, (1.544, 56)),
    (-27.78, 0.03, None),
    (INF, 0.387, None),  # 5: stop
    (-313.761, 2.372, (1.639, 23.5)),
    (7.113, 1.516, None),
    (-3.495, 1.564, (1.544, 56)),
    (-3.613, 0.1, None),
    (18.77, 1.294, (1.66, 20.4)),  # 10
    (23.959, 12.0, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 1.039, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.36678, 7.3603e-05, -1.1731e-06, -1.012e-06, 2.181e-07, -1.3861e-08, 3.7793e-10),
    2: (-99.0, -6.028e-04, 1.2844e-04, -4.1275e-06, -8.2529e-07, 7.4193e-08, -1.6156e-09),
    3: (-4.4461, -8.7379e-04, 1.954e-04, -5.9162e-06, -1.6707e-06, 1.4912e-07, -3.716e-09),
    4: (-19.072, -1.9691e-03, 9.506e-04, -1.9048e-04, 1.8871e-05, -9.4955e-07, 1.8997e-08),
    6: (50.0, -2.5989e-03, 1.0569e-03, -2.5625e-04, 3.1174e-05, -1.8605e-06, 4.3294e-08),
    7: (-0.12611, -1.162e-03, 4.2648e-04, -2.101e-04, 3.5777e-05, -2.4842e-06, 5.4012e-08),
    8: (0.026855, 8.2801e-03, -2.2769e-04, -1.3108e-04, 3.4564e-05, -2.8836e-06, 9.34e-08),
    9: (-2.146, 1.6109e-03, -2.9285e-04, -1.0431e-05, 6.5781e-06, -6.2864e-07, 2.2029e-08),
    10: (24.743, -3.7776e-03, 2.0065e-04, -1.0395e-05, -1.7282e-06, 2.3611e-07, -8.6889e-09),
    11: (11.381, -5.9684e-03, 7.6609e-04, -9.4807e-05, 7.4811e-06, -3.3277e-07, 6.5053e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12078787B2/embodiment-1")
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
