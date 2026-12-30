"""Zoom lens, 8 elements, 38.368 to 102.5 mm, f/4.11 to 8.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d16
    1: (2.0, 0.73252, 7.7642, 7.06793),
    2: (7.90736, 0.37, 3.07868, 26.485546),
    3: (10.30299, 0.7, 1.1, 44.691012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.5218e-06, -1.043e-07, 1.5627e-09, -1.1766e-11),
    10: (0.0, 0.00012323, -4.6225e-08, 1.2523e-08, -3.524e-10),
    11: (0.0, 3.1603e-05, -1.2912e-07, 1.2697e-08, -3.6932e-10),
    15: (0.0, 5.8265e-05, 3.6115e-07, -2.0809e-09, 3.7992e-11),
}  # fmt: skip


def rows(d4, d7, d10, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (11.5582, 2.75, 1.48749),  # 1
        (122.2804, 0.1, None),
        (115.5311, 1.0, 1.8044),
        (29.4402, d4, None),
        (-17.5941, 0.8015, 1.48749),  # 5
        (-63.5759, 0.8436, None),
        (INF, d7, None),
        (16.2511, 3.6484, 1.84666),
        (9.1743, 4.2921, 1.57099),
        (-17.3932, d10, None),  # 10
        (-11.8105, 1.1, 1.7725),
        (1282.9495, 1.0777, None),
        (-56.9184, 3.62, 1.84666),
        (-16.7949, 0.77, None),
        (-12.6636, 1.5, 1.788),  # 15
        (-31.2231, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6327100B1/example-17")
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
