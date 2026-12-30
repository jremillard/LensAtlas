"""Wide-angle lens, 7 elements, 2.2 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    5: (0.157622, 0.006202, -0.00026),
    6: (0.0, 0.0127, 0.000346),
    7: (0.0, -0.00517, 0.0),
    8: (0.0, 0.000124, 0.0),
    10: (15.0, 0.009688, -0.00138),
    11: (-1.44397, -0.00285, 0.000269),
    12: (-4.84012, 0.003132, -0.00027),
    13: (0.225957, -0.01954, 0.004597),
    14: (0.905192, 0.00075, 0.00019),
    15: (61.64189, 0.018517, -0.00326),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.0632, 1.26, 1.7725),  # 1
    (3.17, 2.2102, None),
    (-73.9693, 0.7, 1.6204),
    (2.9163, 0.5551, None),
    (4.3464, 2.0, 1.632),  # 5
    (-32.2432, 0.2, None),
    (-21.4317, 0.8, 1.632),
    (11.6389, 0.2008, None),
    (INF, 0.2, None),
    (9.855, 2.6, 1.4971),  # 10
    (-3.1499, 0.11, None),
    (4.721, 3.0489, 1.5311),
    (-4.65, 0.1, None),
    (-4.25, 0.95, 1.632),
    (-32.2039, 1.1415, None),  # 15
    (INF, 0.8, 1.5167),
    (INF, 1.4878, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10845575B2/example-2")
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
