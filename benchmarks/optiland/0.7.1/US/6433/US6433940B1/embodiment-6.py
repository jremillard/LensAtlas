"""Zoom lens, 10 elements, 39.00131 to 154.972 mm, f/5.07 to 12.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d18
    1: (2.42919, 13.07736, 8.50048),
    2: (12.47865, 6.48724, 29.49424),
    3: (17.14445, 2.5, 71.39986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.0134, 3.5513e-05, -3.5589e-07, 1.3077e-08, -2.3711e-10),
    12: (-1.1562, 5.3599e-05, 1.8661e-07, -1.5844e-09, 1.0255e-11),
}  # fmt: skip


def rows(d4, d11, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-55.282, 1.2, 1.84666),  # 1
        (-120.9191, 0.2, None),
        (22.8989, 2.6969, 1.497),
        (-293.2573, d4, None),
        (-18.495, 1.2226, 1.8044),  # 5
        (12.9349, 3.6678, 1.7552),
        (-50.3791, 0.5546, None),
        (INF, 2.8591, None),
        (16.987, 2.6078, 1.80809),
        (10.5546, 3.973, 1.51633),  # 10
        (-16.4665, d11, None),
        (-30.5029, 0.25, 1.52288),
        (-39.6951, 1.0, 1.7725),
        (235.628, 0.2, None),
        (47.5727, 3.0797, 1.80809),  # 15
        (-115.6313, 3.929, None),
        (-15.082, 1.5, 1.7725),
        (-8611.4904, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6433940B1/embodiment-6")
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
