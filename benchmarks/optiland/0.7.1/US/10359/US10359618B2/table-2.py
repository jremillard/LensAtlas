"""Objective for a stereo laparoscope, visible and near infrared, 10 elements, 2.3648 mm, f/2.219. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.12  # no value depends on it
DISTANCE = 81.942  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00702237, -0.00162401, 4.20459e-05),
    3: (0.0, -0.00143579, 0.000213614, 0.00023927),
    12: (0.0, 3.44743e-05, -5.35069e-06, 1.32396e-05),
    15: (0.0, 0.00732039, 0.000369798, 4.06906e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.6733, 0.7945, 1.755),  # 1
    (2.0905235, 1.3512, None),
    (-13.6475472, 3.0131, 1.84666),
    (-6.7815, 0.6555, 1.456),
    (4.6671, 0.6272, None),  # 5
    (INF, 0.2461, None),
    (4.1972, 2.5515, 1.52855),
    (-2.3834, 0.6555, 1.64049),
    (-5.0337, 0.2411, None),
    (5.0701, 2.9682, 1.456),  # 10
    (-3.1133, 0.6555, 1.65412),
    (6.4136092, 0.2458, None),
    (3.5418, 3.189, 1.52855),
    (-4.9165, 0.6555, 1.755),
    (-10.7926616, 0.492, None),  # 15
    (3.5446, 2.1853, 1.618),
    (5.1137, 0.7779, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10359618B2/table-2")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["bfl"] = focus(lens)
print(json.dumps(out))
