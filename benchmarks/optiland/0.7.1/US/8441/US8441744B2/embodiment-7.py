"""US8441744B2/embodiment-7: miniature camera lens, 4 elements, 4.23 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.493, 0.493, (1.544, 55.9)),
    (5.0147, 0.06, None),
    (12.7664, 0.275, (1.544, 55.9)),
    (-8.5694, 0.402, None),  # 5
    (-1.25378, 0.62, (1.65, 21.4)),
    (-2.22094, 0.595, None),
    (2.36265, 0.895, (1.544, 55.9)),
    (2.04315, 1.0, None),
    (INF, 0.3, (1.516, 64.1)),  # 10
    (INF, 0.334, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.827863, -2.36627e-03, -2.0652e-02, 6.71879e-02, -4.65335e-01, 2.37628e-01, 1.38137e-01, -3.34711e-01),
    3: (20.7653, -3.20616e-01, -1.31133e-01, 4.69845e-01, -2.69503e-01, -2.17433e-01, -9.49384e-02, 1.98731e-01),
    4: (-274.9, -3.5071e-01, 2.19363e-01, 5.57827e-01, -1.06159e-01, -2.94214e-01, -4.87397e-01, 6.09278e-01),
    5: (-1.0, -1.69172e-01, 2.6824e-01, 4.54639e-01, -7.23793e-01, 3.39222e-01, 1.40351e-02, -2.11255e-01),
    6: (-5.5556, -5.06381e-01, 7.20372e-01, -4.71887e-01, 1.34561e-01, -1.46536e-01, 1.7818e-01, -3.3754e-01),
    7: (0.443685, -1.29094e-01, 2.49296e-01, -1.108e-01, 8.21813e-02, -2.2671e-02, -3.79752e-02, 2.32989e-02),
    8: (-13.5233, -1.46738e-01, 5.70781e-02, -1.0453e-02, 2.18394e-04, -1.22095e-04, -1.12987e-04, 5.64775e-05),
    9: (-8.01427, -8.1241e-02, 2.34216e-02, -5.1452e-03, 5.3741e-04, -1.59629e-05, -4.16651e-06, 1.53811e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8441744B2/embodiment-7")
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
