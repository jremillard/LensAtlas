"""Camera lens, 9 elements, 12.284 mm, f/2.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d16, d18
    1: (INF, 2.17158, 15.092487),
    2: (152.41, 0.81998, 16.444087),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00016516, -1.8552e-06, 9.3914e-09, 0.0, 0.0),
    4: (0.0, -3.973e-05, -5.561e-06, -1.4707e-08, -6.1975e-10, 0.0),
    15: (0.0, -8.424e-05, 1.1973e-06, -3.8484e-10, 0.0, 0.0),
    16: (0.0, 5.5262e-05, 1.9772e-06, -9.1438e-09, 4.4737e-10, -3.7042e-12),
}  # fmt: skip


def rows(d16, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (33.391, 1.3, 1.58913),  # 1
        (8.7, 2.563, None),
        (14.957, 1.5, 1.53113),
        (7.763, 2.402, None),
        (11.415, 3.37, 1.90366),  # 5
        (-12810.386, 1.128, None),
        (-18.543, 0.7, 1.84666),
        (-30.437, 1.869, 1.48749),
        (-13.512, 2.056, None),
        (INF, 2.201, None),  # 10
        (-6.924, 0.7, 1.84666),
        (-41.871, 0.1, None),
        (115.593, 4.268, 1.72916),
        (-10.03, 0.1, None),
        (-26.464, 2.25, 1.53113),  # 15
        (-13.646, d16, None),
        (25.463, 3.821, 1.53113),
        (-121.573, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248716B2/example-2")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
