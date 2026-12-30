"""Zoom lens, 9 elements, 38.5 to 135 mm, f/5.4 to 12.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15
    1: (2.5, 12.61, 8.470708),
    2: (11.5, 7.08, 25.655178),
    3: (17.45, 3.0, 60.190943),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 8.8498e-05, -4.2608e-07, 0.0),
    11: (0.0, 0.00015398, -1.0286e-06, 1.9381e-08),
}  # fmt: skip


def rows(d4, d10, d15):
    """Surfaces 1 to 15: radius, thickness, index."""
    return [
        (-27.44, 1.5, 1.84666),  # 1
        (-38.599, 0.1, None),
        (26.107, 3.35, 1.48),
        (-74.762, d4, None),
        (-17.398, 1.5, 1.883),  # 5
        (17.398, 3.2, 1.84),
        (-86.119, 0.2, None),
        (14.745, 1.5, 1.84666),
        (9.178, 3.82, 1.58636),
        (-16.585, d10, None),  # 10
        (-126.0, 2.3, 1.58547),
        (-38.826, 2.84, None),
        (-9.444, 1.5, 1.83012),
        (104.225, 2.7, 1.85),
        (-59.224, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6813090B2/embodiment-2")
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
