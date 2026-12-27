"""US9983388B2/embodiment-5: miniature camera lens, 5 elements, 3.884 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.884 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.38226368, 12.984, (1.565, 58)),  # 1
    (2.998391198, 22.335, None),
    (INF, -1.66, None),  # 3: stop
    (6.49544328, 3.093, (1.565, 58)),
    (-15.46796309, 3.346, None),  # 5
    (99.53716286, 0.93, (1.661, 20.4)),
    (3.320710846, 0.237, None),
    (4.266314191, 3.965, (1.565, 58)),
    (-5.317921619, 0.05, None),
    (7.009271613, 3.185, (1.565, 58)),  # 10
    (8.541425803, 0.45, None),
    (INF, 0.85, (1.517, 64.13)),
    (INF, 0.243, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9889168, 1.666425e-07, -8.854554e-08, -4.56711e-10, 1.859631e-12),
    2: (-0.8300269, -3.567694e-04, -6.642581e-06, -1.333566e-07, -1.859452e-09),
    4: (-0.2027484, 3.87224e-06, -8.725164e-07, 1.981682e-09, 5.133473e-10),
    5: (-5.296646, 7.06519e-04, -2.512365e-05, 6.773139e-07, -8.093223e-09),
    6: (-50.0, -3.448654e-03, 3.146599e-05, -6.008749e-06, 3.831177e-07),
    7: (-2.961067, -3.929386e-04, 6.546139e-05, -1.932822e-06, -6.406132e-08),
    8: (-4.585496, 4.084031e-04, -1.760242e-05, 8.755692e-06, -4.187668e-07),
    9: (-1.249347, -3.302934e-04, 5.352995e-05, -6.812375e-06, 4.957019e-07),
    10: (-4.241599, 1.503803e-03, 5.122319e-05, -1.195085e-05, 8.240801e-07),
    11: (1.150565, -2.48075e-03, -4.583746e-04, -2.020556e-05, 5.698941e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9983388B2/embodiment-5")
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
