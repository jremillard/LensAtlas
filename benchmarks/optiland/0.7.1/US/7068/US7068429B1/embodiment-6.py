"""Zoom lens, 12 elements, 6.34 to 17.92 mm, f/3.59 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d19, d26
    1: (1.0, 13.08, 1.5, -0.055894),
    2: (8.76, 2.07, 4.75, -0.055911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.4866424, -7.9521034e-06, 1.7779858e-07, 5.4449091e-07, -4.3758959e-09),
    16: (8.61999999999e-05, 0.00015422841, 9.8980302e-07, 3.0664117e-07, 1.1749924e-08),
    23: (-0.1119953, 0.00031736049, 8.4828353e-06, 7.1283707e-08, 9.7890431e-09),
    24: (-0.7163253, 0.00060984466, 2.1572691e-06, 7.2392684e-07, -1.9844671e-08),
}  # fmt: skip


def rows(d8, d13, d19, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (-210.4513, 0.8, 1.92286),  # 1
        (15.0, 2.53, None),
        (INF, 9.5, 1.83481),
        (INF, 0.1, None),
        (148.6067, 3.0, 1.62041),  # 5
        (-21.0223, 0.1, None),
        (19.6976, 2.78, 1.72916),
        (-56.3549, d8, None),
        (-34.3434, 0.6, 1.883),
        (9.1343, 1.21, None),  # 10
        (-18.0172, 0.61, 1.51742),
        (9.1052, 1.84, 1.84666),
        (-719.5239, d13, None),
        (INF, 0.5, None),
        (7.2209, 1.5, 1.68893),  # 15
        (-37.2382, 1.74, None),
        (8.6727, 2.06, 1.5168),
        (-19.4659, 0.6, 1.92286),
        (5.1941, d19, None),
        (9.0407, 0.6, 1.92286),  # 20
        (7.2154, 2.56, 1.51823),
        (-30.8714, 2.0, None),
        (-10.2242, 1.3, 1.56865),
        (-8.1092, 6.51, None),
        (INF, 1.0, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7068429B1/embodiment-6")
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
