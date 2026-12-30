"""Zoom lens, 5 elements, 39.2 to 87.1 mm, f/4.66 to 8.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10
    1: (5.0, 14.02, 9.508095),
    2: (4.75, 7.21, 28.124584),
    3: (4.13, 2.7, 55.489176),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.7546, -4.9968e-05, -2.8262e-07, -1.2628e-09, -4.7657e-12),
    9: (-0.7591, -1.9743e-05, 5.5883e-09, -1.2032e-09, 5.9178e-12),
}  # fmt: skip


def rows(d2, d6, d10):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (25.421, 3.0, 1.49241),  # 1
        (24.549, d2, None),
        (157.868, 1.5, 1.834),
        (13.665, 9.98, 1.6968),
        (-17.59, 1.0, None),  # 5
        (INF, d6, None),
        (-29.859, 3.0, 1.57501),
        (-16.275, 3.66, None),
        (-13.043, 1.8, 1.72916),
        (-640.387, d10, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5850312A/example-1")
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
