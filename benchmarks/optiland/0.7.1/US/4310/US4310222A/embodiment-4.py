"""Retrofocus wide-angle lens, 10 elements, 17.34 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.53e-05, 1.505e-08, -2.012e-11, 2.102e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (36.562, 2.5, 1.6968),  # 1
    (18.877, 6.76, None),
    (36.009, 5.31, 1.60311),
    (36.0, 0.16, None),
    (26.936, 1.5, 1.6968),  # 5
    (10.237, 7.52, None),
    (40.279, 12.62, 1.60342),
    (-15.661, 1.116, None),
    (-13.1, 1.0, 1.7725),
    (-27.485, 1.7, None),  # 10
    (87.301, 5.967, 1.69895),
    (-16.511, 1.0, 1.59551),
    (123.783, 1.788, None),
    (-56.858, 1.0, 1.92286),
    (27.983, 4.0, 1.48749),  # 15
    (-15.574, 0.15, None),
    (1652.078, 2.65, 1.7725),
    (-29.01, 36.61, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4310222A/embodiment-4")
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
