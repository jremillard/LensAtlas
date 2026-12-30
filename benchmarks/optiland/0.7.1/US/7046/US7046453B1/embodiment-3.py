"""Zoom lens, 5 elements, 6.233 to 10.449 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.31  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (6.155, 0.226, 0.5),
    2: (2.675, 3.706, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (10.0, -0.00265236, -4.14322e-05, 4.44892e-05, -3.57411e-06, 1.04452e-07),
    2: (-17.93662, 0.0186584, -0.00548912, 0.00112657, -0.000119483, 5.46056e-06),
    7: (10.0, -0.00715584, -0.0207769, 0.0113479, -0.0124601, 0.00290921),
    8: (-10.0, -0.200784, -0.0916909, 0.00628447, -0.00151789, 0.000313116),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (15.146, 0.6, 1.53),  # 1
        (4.577, d2, None),
        (2.36, 1.303, 1.714),
        (-25.167, 0.269, None),
        (-18.123, 0.6, 1.806),  # 5
        (3.984, 0.353, None),
        (7.472, 0.6, 1.586),
        (3.999, d8, None),
        (INF, 1.54, 1.517),
        (-6.65, 3.195, None),  # 10
        (INF, 0.3, 1.517),
        (INF, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7046453B1/embodiment-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
