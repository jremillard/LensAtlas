"""Retrofocus wide-angle lens, 13 elements, 14.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.66e-06, 2.605e-09, -1.106e-11, 2.26e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (44.344, 3.0, 1.6968),  # 1
    (25.494, 10.63, None),
    (56.952, 6.14, 1.6031),
    (58.976, 1.0, None),
    (32.455, 1.5, 1.6968),  # 5
    (15.699, 5.45, None),
    (34.226, 1.5, 1.7725),
    (16.356, 4.18, None),
    (202.88, 2.0, 1.6968),
    (12.66, 12.71, 1.60342),  # 10
    (-41.964, 2.187, None),
    (56.099, 8.88, 1.51742),
    (-13.786, 0.738, None),
    (-12.664, 1.2, 1.7725),
    (-26.477, 1.7, None),  # 15
    (140.256, 7.98, 1.69895),
    (-14.608, 1.0, 1.62606),
    (55.637, 0.846, None),
    (-55.153, 1.0, 1.84666),
    (27.603, 4.24, 1.48749),  # 20
    (-15.512, 0.15, None),
    (111.951, 3.41, 1.60311),
    (-32.396, 36.6, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
