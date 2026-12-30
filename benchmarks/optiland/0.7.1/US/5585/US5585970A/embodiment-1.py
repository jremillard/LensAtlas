"""Zoom lens, 14 elements, 24.7 to 117.002 mm, f/3.63 to 5.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (32.4458, 1.0, 13.8542, 38.100053),
    2: (11.2472, 9.7032, 7.4402, 53.796989),
    3: (1.0, 25.3695, 1.0, 96.032997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.019e-05, -7.017e-09, 7.76e-12, -1.534e-14),
    21: (0.0, 8.64e-06, 2.559e-08, -5.444e-11, -6.038e-14),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (-131.6912, 2.0, 1.67),  # 1
        (28.0231, 1.5, None),
        (41.1438, 7.9, 1.80518),
        (-760.3533, 2.0, 1.72916),
        (35.4254, d5, None),  # 5
        (40.5115, 1.3, 1.84666),
        (25.2255, 6.5, 1.48749),
        (-65.286, 0.1, None),
        (32.9756, 7.0, 1.48749),
        (-45.4583, 1.3, 1.8061),  # 10
        (325.9241, 0.1, None),
        (40.038, 5.0, 1.60562),
        (-511.1512, d13, None),
        (INF, 1.5, None),
        (-117.9745, 3.0, 1.84666),  # 15
        (-24.5271, 1.1, 1.5168),
        (37.525, 2.5, None),
        (-26.7507, 1.1, 1.8475),
        (-289.2668, d19, None),
        (90.24, 5.5, 1.6516),  # 20
        (-30.494, 0.1, None),
        (54.2164, 6.0, 1.48749),
        (-51.8277, 1.2, 1.80518),
        (341.9931, d24, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5585970A/embodiment-1")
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
