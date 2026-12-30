"""Wide-angle projection lens for a mirror chip, 10.27 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.882, -5.95803e-06, -3.40314e-09, -3.55198e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (80.4266, 4.3, 1.6204),  # 1
    (38.3472, 14.6969, None),
    (79.3991, 3.3, 1.6584),
    (31.1625, 6.9024, None),
    (37.7721, 3.8, 1.5305),  # 5
    (17.9192, 92.0019, None),
    (196.242, 5.1208, 1.7433),
    (-141.204, 21.799, None),
    (39.2986, 4.9293, 1.5814),
    (247.087, 19.1733, None),  # 10
    (INF, 1.7269, None),
    (-41.4259, 2.4999, 1.8061),
    (38.6209, 0.3322, None),
    (61.0028, 3.8431, 1.4875),
    (-27.194, 17.0348, None),  # 15
    (169.499, 3.2805, 1.8061),
    (28.2157, 8.8764, 1.4875),
    (-49.9146, 1.573, None),
    (37.9685, 8.9998, 1.497),
    (-49.6922, 4.8, None),  # 20
    (INF, 24.0, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
