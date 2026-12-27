"""US10295785B2/embodiment-4: miniature camera lens, 7 elements, 6.394 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.394 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.044, None),  # 1: stop
    (12.04059474, 1.13, (1.565, 58)),
    (385.2806204, 0.561, None),
    (6.701006058, 0.373, (1.661, 20.4)),
    (4.471826758, 0.159, None),  # 5
    (7.229505064, 1.778, (1.565, 58)),
    (-22.01447052, 0.433, None),
    (-4.153577955, 1.87, (1.565, 58)),
    (-3.757419161, 0.05, None),
    (-14.29842415, 0.855, (1.565, 58)),  # 10
    (-3.484805726, 0.05, None),
    (2.910537943, 0.909, (1.661, 20.4)),
    (1.727903131, 1.102, None),
    (2.776337406, 0.2, (1.583, 30.2)),
    (2.386121079, 1.8, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.166, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-50.0, 8.830973e-04, -8.50189e-04, 9.219905e-05, -1.531279e-05),
    3: (-50.0, -7.213483e-03, -2.757406e-04, -1.329887e-05, -3.739223e-06),
    4: (-50.0, -1.259538e-03, -1.7652e-03, 1.264264e-04, -1.735637e-05),
    5: (-23.95005, -1.168592e-03, -6.681966e-04, 2.0951e-05, -1.33815e-07),
    6: (-48.12195, -4.413398e-03, 2.74077e-05, 1.275517e-06, 3.930858e-07),
    7: (-28.70525, -3.51313e-03, -4.21511e-05, -1.587286e-05, 1.046401e-06),
    8: (-4.863998, -3.178866e-03, 1.248771e-04, 1.359462e-05, -4.227925e-07),
    9: (-0.3742042, -1.13094e-04, -4.047841e-05, 9.299991e-06, 1.934461e-07),
    10: (8.794064, 2.188802e-03, 3.13258e-05, -9.304038e-07, 2.392809e-08),
    11: (-5.12238, 2.811609e-03, -1.148146e-05, -5.762446e-07, -1.662411e-08),
    12: (-3.833102, -2.760246e-03, -9.62102e-05, 4.093621e-06, -1.938157e-07),
    13: (-2.854968, -3.391293e-03, 4.741968e-05, 2.633803e-07, -9.286889e-09),
    14: (-32.33707, -8.670047e-04, 1.012698e-05, 1.158592e-07, -1.243154e-09),
    15: (-17.06697, 5.920706e-05, -2.099051e-05, 2.734079e-07, -8.109272e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295785B2/embodiment-4")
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
