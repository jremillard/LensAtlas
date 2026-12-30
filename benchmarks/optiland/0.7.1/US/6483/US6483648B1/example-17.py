"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.24 to 4.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.9, 12.237, 1.14, 13.75, 38.841205),
    2: (20.777, 4.382, 11.256, 7.615, 52.619644),
    3: (35.0, 1.122, 36.032, 0.15, 52.240378),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -3.2997e-06, 6.1402e-09, 3.5468e-10, 0.0),
    8: (0.0, 3.7305e-06, 3.2973e-09, -3.195e-09, 1.8754e-11),
    15: (0.0, -4.9222e-05, 1.5884e-08, 1.0595e-10, -8.3897e-13),
    16: (0.0, -7.1882e-06, -2.3229e-08, -6.0073e-10, 3.788e-12),
    22: (0.0, -2.2483e-05, -3.5594e-09, -9.0793e-11, -4.0807e-15),
    23: (0.0, 8.5333e-06, -5.0694e-09, -1.0354e-10, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (70.826, 1.0, 1.84666),  # 1
        (43.617, 8.3, 1.497),
        (-510.138, 0.1, None),
        (40.87, 4.7, 1.497),
        (254.034, d5, None),  # 5
        (54.673, 0.85, 1.72916),
        (13.132, 5.378, None),
        (-25.077, 0.85, 1.7725),
        (24.387, 0.1, None),
        (25.057, 4.7, 1.84666),  # 10
        (-28.485, 3.498, None),
        (-17.701, 0.75, 1.7725),
        (464.466, d13, None),
        (INF, 0.85, None),
        (23.51, 3.75, 1.497),  # 15
        (-19.292, d16, None),
        (-26.953, 0.8, 1.7725),
        (337.402, d18, None),
        (33.463, 4.98, 1.48749),
        (-22.76, 0.7, 1.6668),  # 20
        (-174.71, 0.1, None),
        (66.809, 4.048, 1.497),
        (-23.806, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6483648B1/example-17")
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
