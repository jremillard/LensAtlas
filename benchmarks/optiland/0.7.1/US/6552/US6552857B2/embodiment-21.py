"""Lens with several focus positions, 8 elements, 114.89 to 123.83 mm, f/2.9 to 3.1. Optiland 0.7.1.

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

POSITIONS = {  # d6, d13, d15, d17
    1: (21.62, 17.58, 3.29, 59.0),
    2: (21.62, 1.0, 5.54, 73.32),
    3: (4.17, 23.29, 3.29, 59.0),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.1713e-06, 2.3419e-10, 3.0228e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (94.233, 6.49, 1.618),  # 1
        (-864.309, 2.59, None),
        (66.957, 6.67, 1.618),
        (133.151, 2.84, None),
        (-688.979, 1.5, 1.72151),  # 5
        (117.321, d6, None),
        (INF, 3.84, None),
        (-51.412, 1.57, 1.53172),
        (55.245, 3.99, None),
        (-134.894, 3.38, 1.7725),  # 10
        (-62.571, 0.1, None),
        (66.381, 7.71, 1.5924),
        (-71.537, d13, None),
        (-151.613, 5.44, 1.7725),
        (-44.636, d15, None),  # 15
        (-38.543, 1.77, 1.66672),
        (-2464.682, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6552857B2/embodiment-21")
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
