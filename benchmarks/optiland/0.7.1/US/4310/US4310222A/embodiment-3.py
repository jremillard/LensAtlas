"""Retrofocus wide-angle lens, 15 elements, 14.2 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.452e-06, 2.539e-09, -1.049e-11, 2.118e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (41.022, 3.1, 1.6968),  # 1
    (25.486, 11.61, None),
    (59.586, 5.8, 1.60311),
    (53.247, 0.15, None),
    (31.755, 1.7, 1.6968),  # 5
    (16.408, 5.63, None),
    (32.689, 1.3, 1.7725),
    (16.569, 5.98, None),
    (327.3, 1.5, 1.6968),
    (13.739, 10.42, 1.60342),  # 10
    (-62.67, 2.2, None),
    (INF, 1.8, 1.51633),
    (INF, 0.8, None),
    (50.943, 6.24, 1.51118),
    (-12.241, 1.0, 1.6968),  # 15
    (-14.812, 1.14, None),
    (-13.815, 0.9, 1.7725),
    (-26.056, 1.7, None),
    (122.96, 9.74, 1.69895),
    (-17.987, 2.15, 1.59551),  # 20
    (56.343, 0.68, None),
    (-160.37, 0.8, 1.92286),
    (28.576, 4.77, 1.48749),
    (-17.792, 0.15, None),
    (219.82, 2.75, 1.7725),  # 25
    (-42.458, 36.3, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-3")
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
