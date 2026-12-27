"""US12800884B2/table-9: camera lens, 6 elements, 17 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 17 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (6.9396, 0.3, (1.535, 55.73)),  # 1
    (6.5278, 0.2473, None),
    (7.5817, 0.3, (1.639, 23.49)),
    (5.1562, 0.1692, None),
    (4.9781, 1.0835, (1.535, 55.73)),  # 5
    (28.0028, 0.4, None),
    (INF, 2.3, (1.717, 29.5)),
    (INF, 2.6, (1.717, 29.5)),
    (INF, 1.5, None),
    (4.4324, 0.5, (1.544, 55.99)),  # 10
    (6.8425, 0.3, None),  # 11: stop
    (3.3432, 0.5, (1.639, 23.49)),
    (2.4215, 0.5, None),
    (3.0382, 0.7, (1.639, 23.49)),
    (2.8618, 4.0, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 4.129, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.7349e-05, 3.9811e-06, 2.0718e-07, 1.375e-08),
    2: (0.0, 4.4202e-05, -3.5396e-06, -2.4412e-07, -1.4705e-08),
    3: (0.0, 6.8457e-06, 1.3726e-06, 4.9963e-08, 1.7244e-09),
    4: (0.0, 1.1637e-05, 1.4177e-06, 6.2764e-08, 9.9268e-09),
    5: (0.0, -7.7969e-06, -7.676e-06, -3.5121e-07, -2.7709e-08),
    6: (0.0, -3.7344e-05, 1.1286e-05, 4.3633e-07, 1.9049e-08),
    10: (0.0, -1.0734e-04, 4.4178e-05, 6.4693e-05, 3.5935e-05),
    11: (0.0, 2.644e-04, 1.0076e-05, 7.852e-05, 6.0939e-05),
    12: (0.0, 2.1221e-04, 1.3926e-04, -3.9247e-05, -8.0228e-06),
    13: (0.0, -1.0163e-04, 1.3319e-04, 1.2722e-04, -1.0935e-04),
    14: (0.0, -2.2756e-04, -4.3703e-04, -1.3238e-04, 4.3058e-05),
    15: (0.0, -9.8133e-04, -1.2161e-03, -2.3425e-04, 7.1905e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12800884B2/table-9")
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
