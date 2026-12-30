"""Zoom lens, 10 elements, 28.8 to 58.6 mm, f/4.1 to 8.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (11.6237, 3.727121),
    2: (6.2244, 15.339764),
    3: (1.8177, 34.620848),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.287e-06, 8.718e-08, -6.13e-10, 1.132e-12),
}  # fmt: skip


def rows(d12, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (22.706, 3.3, 1.7481),  # 1
        (31.963, 3.0, None),
        (-32.819, 2.0, 1.84042),
        (11.367, 8.6, 1.57501),
        (-39.26, 0.6, None),  # 5
        (24.508, 2.4, 1.6968),
        (INF, 0.5, None),
        (INF, 3.6, 1.51835),
        (-12.156, 1.7, 1.86074),
        (-17.739, 2.13, None),  # 10
        (INF, 1.2, 1.75692),
        (-104.455, d12, None),
        (-19.677, 3.3, 1.80218),
        (-14.016, 2.5, None),
        (-12.984, 1.4, 1.80384),  # 15
        (-18.925, 2.8, None),
        (-12.6, 1.3, 1.62041),
        (-87.211, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5144489A/embodiment-2")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
