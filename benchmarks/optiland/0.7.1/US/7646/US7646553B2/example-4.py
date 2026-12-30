"""Miniature camera lens, 3 elements, 4.51 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.49535321, 0.0015735059, 0.010387112, -0.005673222, 0.00044033552),
    2: (4.5589316, -0.011100094, 0.011264783, -0.031637528, 0.0083917015),
    4: (-0.69013539, 0.0027347717, -0.17159526, 0.095641349, -0.090838576),
    5: (0.2140806, -0.0090149917, 0.0015387141, -0.0061171216, 0.0016391751),
    6: (-4.9005771, -0.13978512, 0.036893316, -0.0036140114, 0.00011878957),
    7: (-4.2824462, -0.079345867, 0.013482111, -0.0012844399, 6.3484118e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.879, 0.897, 1.6691),  # 1
    (5.181, 0.224, None),
    (INF, 0.793, None),
    (-3.445, 1.347, 1.5834),
    (-3.371, 0.1, None),  # 5
    (2.137, 0.6, 1.53048),
    (1.323, 0.5, None),
    (INF, 0.5, 1.5168),
    (INF, 0.371684, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7646553B2/example-4")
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
