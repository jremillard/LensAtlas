"""Retrofocus wide-angle lens, 11 elements, 5.52 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0001111, -1.823e-07, -6.583e-11, 6.906e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (49.0189, 2.3, 1.6968),  # 1
    (15.0921, 4.48, None),
    (47.2056, 4.0, 1.60311),
    (47.2056, 1.0, None),
    (21.34, 1.0, 1.6968),  # 5
    (8.3649, 5.685, None),
    (514.905, 1.5, 1.6968),
    (7.745, 9.46, 1.60342),
    (-139.463, 1.3, None),
    (33.6069, 7.295, 1.60342),  # 10
    (-16.1228, 1.6, None),
    (-10.9129, 1.0, 1.7725),
    (-18.1377, 1.7, None),
    (131.723, 6.376, 1.59551),
    (35.387, 0.927, None),  # 15
    (-489.874, 0.7, 1.92286),
    (16.7027, 3.684, 1.48749),
    (-11.9649, 0.15, None),
    (23.5946, 2.925, 1.7725),
    (-31.1173, 17.2, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-5")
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
