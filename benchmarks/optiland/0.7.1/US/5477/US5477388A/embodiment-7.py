"""Camera lens, 10 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K
    2: (-1.0,),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (733.445, 5.464, 1.77279),  # 1
    (96.873, 109.289, None),
    (226.711, 26.719, 1.77279),
    (96.883, 109.289, 1.59507),
    (1255.857, 1.639, None),  # 5
    (123.439, 43.715, 1.60342),
    (245.521, 16.393, None),
    (330.203, 19.672, 1.57501),
    (-61.987, 10.928, 1.7481),
    (-477.301, 10.928, None),  # 10
    (-462.429, 26.229, 1.80411),
    (-99.306, 5.464, 1.80518),
    (275.371, 10.928, None),
    (-249.244, 14.754, 1.62041),
    (-104.473, 1.092, None),  # 15
    (327.801, 19.13, 1.62041),
    (-210.719, 206.01, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5477388A/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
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
