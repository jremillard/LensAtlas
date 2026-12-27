"""US10215965B2/embodiment-6: wide-angle lens, 6 elements, 1.81 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.81 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.952, 0.35, (1.544, 56)),  # 1
    (3.229, 3.287, None),
    (-3.038, 1.5, (1.634, 23.8)),
    (-4.134, 1.896, None),
    (INF, 0.05, None),  # 5: stop
    (4.299, 0.605, (1.544, 56)),
    (-3.618, 1.373, None),
    (392.901, 0.993, (1.544, 56)),
    (-1.644, 0.186, None),
    (-1.286, 0.837, (1.66, 20.4)),  # 10
    (12.751, 0.133, None),
    (-4.413, 0.858, (1.544, 56)),
    (-1.131, 0.5, None),
    (INF, 0.54, (1.517, 64.2)),
    (INF, 0.746, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-10.594, -4.1404e-05, 2.1123e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.81776, -2.2098e-03, 4.5122e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.63813, 6.4747e-03, 4.7706e-05, -2.7063e-05, 8.4284e-07, 0.0, 0.0, 0.0),
    4: (-0.93035, 1.2888e-02, -1.2155e-03, 5.4045e-04, -6.1461e-05, 0.0, 0.0, 0.0),
    6: (-2.2893, 2.1193e-02, -1.3945e-02, 2.6686e-02, -1.645e-02, 4.8398e-03, 5.913e-15, 0.0),
    7: (-1.4234, 1.8223e-02, -4.3437e-03, 1.0781e-02, -5.4073e-03, 2.6725e-03, 5.0034e-15, 0.0),
    8: (-90.0, 2.1335e-02, -1.8008e-02, 5.3825e-03, -1.7687e-03, 1.4429e-13, 0.0, 0.0),
    9: (-5.3763, 1.4672e-02, -4.2477e-02, -2.0684e-03, 5.506e-03, -7.6672e-04, 8.2069e-16, 0.0),
    10: (-1.1887, 5.362e-02, -4.3161e-02, 5.2814e-03, 1.6683e-03, 0.0, 0.0, 0.0),
    11: (-90.0, -5.1033e-02, 2.467e-02, -7.8981e-03, 1.0986e-03, -3.0278e-05, 0.0, 0.0),
    12: (-8.5141, 3.3879e-02, 1.3532e-03, -1.5754e-03, 2.219e-04, -8.2616e-06, -5.3866e-08, 0.0),
    13: (-0.93066, 9.4745e-02, 1.7641e-02, -7.0295e-03, 1.0101e-03, -8.8587e-05, 2.9551e-06, 1.9601e-19),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10215965B2/embodiment-6")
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
