"""Retrofocus wide-angle lens, 12 elements, 5.52 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0001099, -1.747e-07, -1.411e-11, 6.88e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (47.3142, 2.3, 1.6968),  # 1
    (14.9039, 4.613, None),
    (46.113, 4.0, 1.60311),
    (46.113, 1.0, None),
    (21.4146, 1.0, 1.6968),  # 5
    (8.4483, 5.667, None),
    (577.663, 1.5, 1.6968),
    (7.603, 9.482, 1.60342),
    (-220.61, 1.3, None),
    (30.088, 6.54, 1.60342),  # 10
    (-13.4264, 1.0, 1.6968),
    (-16.0569, 1.672, None),
    (-10.9266, 1.0, 1.7725),
    (-18.0916, 1.7, None),
    (131.185, 5.98, 1.59551),  # 15
    (35.313, 0.92, None),
    (-488.534, 0.7, 1.92286),
    (16.7051, 3.605, 1.48749),
    (-11.9702, 0.15, None),
    (23.5131, 2.961, 1.7725),  # 20
    (-31.1174, 17.4, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-6")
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
