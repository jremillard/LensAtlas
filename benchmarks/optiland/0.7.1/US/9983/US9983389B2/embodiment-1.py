"""Camera lens, 7 elements, 1.91 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.001831003, -0.0003217512, 2.549459e-05, -1.006344e-06, 1.5888e-08),
    4: (-1.0, 0.004787824, 0.0002620185, -0.0001585471, 2.794546e-05, -1.452945e-06),
    7: (0.0, -0.0002686071, 2.524613e-05, -3.57246e-06, 0.0, 0.0),
    8: (0.0, 0.0007391219, 5.583116e-06, -2.282075e-06, 0.0, 0.0),
    14: (0.0, -0.002943548, 4.49706e-05, -1.260481e-06, 0.0, 0.0),
    15: (0.0, 0.001399891, -0.0001114917, 4.880255e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (13.441, 0.8, 1.835),  # 1
    (4.967, 2.12, None),
    (12.233, 0.75, 1.74),
    (3.016, 3.05, None),
    (-4.55, 2.3, 1.804),  # 5
    (-10.0, 0.58, None),
    (6.615, 1.9, 1.805),
    (-13.478, 1.4, None),
    (INF, 0.11, 1.511),
    (INF, 1.8, None),  # 10
    (5.196, 2.2, 1.618),
    (-3.5, 0.45, 1.847),
    (7.906, 0.75, None),
    (5.025, 2.8, 1.689),
    (-8.064, 1.81, None),  # 15
    (INF, 0.5, 1.517),
    (INF, 0.52, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9983389B2/embodiment-1")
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
