"""Zoom lens, 5 elements, 6.91068 to 13.7493 mm, f/3.8 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.34  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (16.10659, 6.45415, 0.97467, 0.964013),
    2: (6.38314, 6.45415, 3.11298, 0.960745),
    3: (1.54433, 6.45415, 5.23011, 0.955707),
    4: (16.10659, 6.14064, 1.28558, 0.964355),
    5: (6.38314, 5.95247, 3.61017, 0.961598),
    6: (1.54433, 5.74784, 5.93037, 0.957125),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.062688, 0.000105326, 8.5942e-08, 2.45358e-08),
    8: (0.002297, -0.000739471, -5.26376e-05, -7.57457e-07),
    9: (0.005156, 0.00303835, 0.000134683, 2.61054e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius, thickness, index."""
    return [
        (17.92282, 0.8, 1.806104),  # 1
        (5.91626, 3.106986, None),
        (7.50599, 1.885743, 1.803701),
        (9.58776, d4, None),
        (INF, 1.92092, None),  # 5
        (4.47326, 2.302781, 1.766277),
        (-23.9138, 0.391185, None),
        (-37.05972, 0.8, 1.80645),
        (5.37284, d9, None),
        (19.87692, 1.598789, 1.5491),  # 10
        (-78.0983, d11, None),
        (INF, 2.9, 1.5168),
        (INF, d13, None),  # 13
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6124987A/table-4")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_g1"] = focal_length(build(table[0:4], first=1))
out["f_g2"] = focal_length(build(table[4:11], first=5))
out["f_e5"] = focal_length(build(table[9:11], first=10))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
