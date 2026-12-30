"""Zoom lens, 5 elements, 24.6 to 46.7 mm, f/4.1 to 7.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (6.7, 5.7),
    2: (3.46, 14.7),
    3: (1.1, 27.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.00035559, -1.59678e-05, 5.85032e-07, -4.68799e-08),
    6: (0.0, -4.98895e-05, -1.38253e-05, 6.15923e-07, -4.01522e-08),
    7: (0.0, 0.000207113, 7.66979e-06, -2.49047e-07, 3.08102e-09),
    8: (0.0, 8.23996e-05, 5.53243e-06, -1.43795e-07, 1.51245e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (9.134, 1.5, 1.54814),  # 1
        (11.591, 1.9, None),
        (-13.355, 0.7, 1.80518),
        (-57.507, 2.5, None),
        (19.365, 3.0, 1.58313),  # 5
        (-10.632, d6, None),
        (-36.638, 2.0, 1.497),
        (-37.4, 5.02, None),
        (-7.821, 1.1, 1.72916),
        (-22.153, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5933284A/example-1")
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
