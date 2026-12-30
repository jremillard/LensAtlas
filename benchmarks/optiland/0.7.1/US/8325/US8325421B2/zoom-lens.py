"""Projection zoom lens, 11 elements in five groups. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.92  # no value depends on it

POSITIONS = {  # d4, d10, d12, d19, d32
    1: (16.398, 13.5166, 2.767, 0.1684, 0.0),
    2: (10.509, 9.951, 7.811, 7.838, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2002793, -5.951076e-06, -1.035487e-08, -2.105335e-11, -6.272113e-14, 1.737729e-15, -3.338993e-18, -5.721236e-21),
    2: (-0.4183628, -3.52941e-06, -1.076255e-08, -1.54443e-10, -6.120549e-13, -1.052326e-15, 1.235331e-16, -5.397007e-19),
}  # fmt: skip


def rows(d4, d10, d12, d19, d32):
    """Surfaces 1 to 32: radius, thickness, index."""
    return [
        (25.366, 1.38, 1.531),  # 1
        (12.695, 8.695, None),
        (-46.313, 1.796, 1.516),
        (39.849, d4, None),
        (82.939, 4.5517, 1.805),  # 5
        (-56.058, 0.1309, None),
        (40.56, 4.39599, 1.48),
        (-38.189, 1.10259, 1.805),
        (-188.675, 0.1201817, None),
        (INF, d10, None),  # 10
        (45.786, 5.405, 1.48),
        (-46.632, d12, None),
        (58.709, 0.8968, 1.698),
        (22.539, 6.0639, None),
        (-16.505, 4.9438, 1.846),  # 15
        (53.026, 5.6857, 1.48),
        (-19.096, 0.1309, None),
        (120.809, 3.1272, 1.846),
        (-58.9558, d19, None),
        (35.3928, 4.319, 1.603),  # 20
        (-239.1936, 3.85, None),
        (INF, 21.0, 1.52),
        (INF, 1.24, None),
        (INF, 0.55, 1.52),
        (INF, 0.215, 1.51),  # 25
        (INF, 1.9, None),
        (INF, 0.5, 1.458),
        (INF, 0.2, 1.51),
        (INF, 3.087, None),
        (INF, 0.7, 1.458),  # 30
        (INF, 1.2, 1.51),
        (INF, d32, None),  # 32
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8325421B2/zoom-lens")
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
