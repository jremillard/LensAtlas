"""US12210139B2/embodiment-6: wide-angle lens, 10 elements, 6.48 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.48 / 1.64

ROWS = [  # radius, thickness, (index, Abbe number)
    (160.0026, 0.7, (1.693, 53.2)),  # 1
    (5.7194, 2.011, None),
    (42.065, 2.227, (1.923, 20.9)),
    (-23.8861, -0.082, None),
    (INF, 0.483, None),  # 5: stop
    (-8.395, 3.128, (1.847, 23.8)),
    (-175.4386, 0.005, (1.514, 38.8)),
    (-175.4386, 2.365, (1.729, 54.7)),
    (-8.6236, 0.491, None),
    (INF, -0.441, None),  # 10
    (14.6621, 4.203, (1.806, 40.7)),
    (-11.1977, 0.05, None),
    (-188.6792, 3.231, (1.729, 54.7)),
    (-8.0719, 0.005, (1.514, 38.8)),
    (-8.0719, 0.7, (1.805, 25.5)),  # 15
    (9.4058, 1.491, None),
    (12.3839, 4.985, (1.729, 54.7)),
    (-196.0784, 1.5, None),
    (INF, 0.9, (1.517, 64.2)),
    (INF, 2.049, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-95.0, 1.9065e-03, -1.5739e-04, 8.38189e-06, -2.32138e-07, 2.52835e-09),
    2: (-1.53989, 3.77588e-03, -2.97686e-05, -7.16523e-06, 1.26619e-06, -1.77876e-08),
    11: (2.3241, -1.91023e-04, 3.1202e-06, -1.35758e-07, 4.41087e-09, -1.93072e-11),
    12: (0.0501794, 2.26127e-04, 2.39755e-06, 2.25216e-08, -1.74476e-09, 9.2703e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 5: 8, 6: 11, 7: 13, 9: 15, 10: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12210139B2/embodiment-6")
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
