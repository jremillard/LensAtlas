"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23, d25, d27
    1: (13.2561, 0.6168, 9.137, 0.7312, 9.331, 0.499172),
    2: (4.471, 12.7093, 5.8296, 2.7585, 7.3037, 0.499043),
    3: (0.9229, 21.087, 1.0, 7.8003, 2.2619, 0.49773),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00010262, -1.0226e-06, 1.0248e-08, -9.6537e-11),
    23: (0.0, 0.00092146, 1.1444e-05, -2.1929e-06, 5.1818e-08),
    24: (0.0, -0.00012146, 2.954e-06, -4.2768e-07, 1.0786e-08),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (349.546, 0.7, 1.82114),  # 1
        (11.047, 3.0, None),
        (INF, 13.85, 1.90366),
        (INF, 0.1, None),
        (25.715, 2.0, 1.92286),  # 5
        (-52.076, 0.6, 1.8061),
        (19.218, d7, None),
        (39.746, 0.6, 1.84666),
        (13.291, 2.46, 1.72916),
        (-65.314, 0.1, None),  # 10
        (16.957, 1.95, 1.72916),
        (-181.542, d12, None),
        (-14.476, 0.908, 1.92286),
        (-6.657, 0.6, 1.8042),
        (13.066, d15, None),  # 15
        (INF, 0.5, None),
        (6.933, 1.82, 1.58144),
        (-94.51, 2.86, None),
        (8.175, 2.8, 1.497),
        (-4.927, 0.6, 1.80518),  # 20
        (58.521, 1.03, None),
        (-7.794, 0.7, 1.607),
        (-118.211, d23, None),
        (75.574, 2.25, 1.53048),
        (-8.393, d25, None),  # 25
        (INF, 0.5, 1.5168),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7630139B2/example-2")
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
