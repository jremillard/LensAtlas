"""Zoom lens, 10 elements, 4.43 to 61.89 mm, f/3.29 to 5.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19
    1: (0.4, 18.471, 5.43, 4.861),
    2: (8.276, 3.498, 3.491, 13.877),
    3: (18.712, 1.333, 23.743, 4.652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.3844, -0.00115854, -4.36641e-05, -1.34805e-06, -1.01686e-07),
    14: (0.0, -8.55484e-06, -1.40015e-05, -1.80618e-06, 7.2019e-08),
    18: (0.0, 7.65238e-05, -5.83692e-06, 2.26681e-08, 1.7255e-09),
    19: (0.0, 0.00013337, -1.01203e-05, 1.62454e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (27.179, 0.9, 1.90366),  # 1
        (18.778, 3.518, 1.497),
        (92.739, 0.1, None),
        (19.167, 2.725, 1.59282),
        (71.461, d5, None),  # 5
        (46.73, 0.57, 1.883),
        (5.409, 3.101, None),
        (-20.159, 0.57, 1.883),
        (20.159, 0.303, None),
        (12.786, 1.406, 1.94595),  # 10
        (474.661, d11, None),
        (INF, 0.417, None),
        (6.636, 2.43, 1.58313),
        (-14.895, 0.1, None),
        (6.274, 1.28, 1.497),  # 15
        (-32.927, 0.42, 1.6727),
        (4.281, d17, None),
        (15.232, 1.673, 1.58313),
        (-92.982, d19, None),
        (INF, 0.8, 1.5168),  # 20
        (INF, 0.81, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8503100B2/table-5")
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
