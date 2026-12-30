"""Zoom lens, 11 elements, 39.151 to 101.998 mm, f/2.9 to 6.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (1.0002, 15.3002, 7.799),
    2: (13.3102, 1.0, 64.378),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-100.0, 4.971736374e-05, 9.326790423e-08, 4.473904272e-10, 3.85668185e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (-23.079, 1.24, 1.7552),  # 1
        (-36.946, 0.1, None),
        (-460.172, 2.22, 1.497),
        (-25.636, d4, None),
        (INF, 4.46, None),  # 5
        (-23.767, 0.8, 1.6228),
        (10.426, 4.6, 1.81474),
        (183.48, 1.07, None),
        (-44.482, 2.33, 1.6779),
        (-163.268, 0.15, None),  # 10
        (129.905, 5.0, 1.618),
        (-25.942, 0.12, None),
        (323.496, 5.18, 1.497),
        (-11.925, 1.08, 1.84666),
        (-18.549, d15, None),  # 15
        (INF, 2.68, 1.84666),
        (-45.045, 0.12, None),
        (-208.847, 1.4, 1.8042),
        (39.665, 6.8, None),
        (-19.405, 1.5, 1.8042),  # 20
        (-57.51, d21, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5956185A/example-8")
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
print(json.dumps(out))
