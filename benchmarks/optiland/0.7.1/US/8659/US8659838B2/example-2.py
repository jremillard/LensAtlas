"""Miniature camera lens, 5 elements, 4.748 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.64861

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.4241, -0.020579, -0.0065954, -0.017022, 0.015702, -0.011341, 0.002246, 0.0, 0.0, 0.0),
    2: (-535300.0, -0.04667, -0.0028532, -0.028012, 0.054124, -0.052325, 0.018235, 0.0, 0.0, 0.0),
    4: (-3.846, -0.064781, 0.1176, -0.1255, 0.082698, 0.0051957, -0.033205, 0.0, 0.0, 0.0),
    5: (-2411200000.0, -0.10389, 0.22431, -0.24444, 0.20334, -0.099205, 0.019871, -0.00073342, -0.000715304, 0.0006002),
    6: (-90.503, -0.027118, 0.028755, -0.017438, 0.0052812, -0.00025675, -0.00019077, 0.0, 0.0, 0.0),
    7: (-0.11139, -0.013314, -0.0027155, -0.0009125, -0.00048037, -8.5373e-05, 3.7482e-05, 0.0, 0.0, 0.0),
    8: (0.0, -0.022349, -0.0020542, -0.0031736, 0.00021273, 2.4503e-05, -7.1008e-05, 0.0, 0.0, 0.0),
    9: (0.0, -0.013116, -0.00090098, -0.0005255, -8.1182e-05, 2.7656e-05, -1.6089e-06, 0.0, 0.0, 0.0),
    10: (0.0, -0.12662, 0.023965, -0.0019989, -0.00020814, 9.4413e-05, -6.6522e-06, 0.0, 0.0, 0.0),
    11: (-8.8902, -0.045365, 0.0093394, -0.0014017, 0.00011564, -4.8278e-06, 1.2485e-07, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.093, 0.518, 1.58913),  # 1
    (305.69, 0.064, None),
    (INF, 0.414, None),
    (-3.524, 0.35, 1.632),
    (7160.168, 0.158, None),  # 5
    (5.164, 1.139, 1.5447),
    (-2.255, 0.088, None),
    (28.008, 0.399, 1.5447),
    (6.7, 1.152, None),
    (-102.361, 0.619, 1.5447),  # 10
    (2.233, 0.455, None),
    (INF, 0.145, 1.516),
    (INF, 0.498, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US8659838B2/example-2")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
lens = build(ROWS, angle=37.952)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
