"""Zoom lens, 7 elements, 6.35 to 20.92 mm, f/2.8 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d12, d14
    1: (19.498, 4.871, 2.605),
    2: (5.889, 12.082, 2.37),
    3: (1.22, 19.182, 2.572),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.52632e-05, -4.47801e-06, 1.14446e-08, 4.94698e-09),
    4: (0.0, -0.000140723, -5.68029e-06, 4.18709e-08, 3.68421e-09),
    11: (0.0, -0.00655553, -3.85862e-05, -1.34483e-05, 3.43626e-06),
    12: (0.0, -0.00372742, 0.00010061, 8.6567e-06, 1.80242e-06),
    13: (0.0, 0.000430598, -0.000167363, 1.2565e-05, -3.06367e-07),
    14: (0.0, 0.00102706, -0.000193241, 1.36615e-05, -3.19208e-07),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.6, 1.62041),  # 1
        (7.4389, 2.589, None),
        (16.0265, 1.7, 1.583),
        (48.5052, d4, None),
        (INF, 0.1, None),  # 5
        (11.9229, 1.0, 1.84666),
        (12.2152, 0.1, None),
        (5.9316, 3.068, 1.835),
        (-6.4249, 1.196, 1.72825),
        (6.365, 0.644, None),  # 10
        (24.5917, 0.88, 1.5247),
        (18.5252, d12, None),
        (63.7441, 1.65, 1.5247),
        (-10.4807, d14, None),
        (INF, 0.4, 1.45847),  # 15
        (INF, 1.0, None),
        (INF, 0.5, 1.56882),
        (INF, 0.6, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7742236B2/embodiment-3")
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
