"""Camera lens, 13 elements, 53.73 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19
    1: (0.93, 8.52, 1.53, 12.97),
    2: (4.19, 5.25, 7.18, 7.32),
    3: (8.29, 1.16, 13.34, 1.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -7.30784e-06, 1.17385e-08, -1.9093e-10),
}  # fmt: skip


def rows(d5, d10, d16, d19):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (32.481, 3.23, 1.6516),  # 1
        (-79.222, 0.15, None),
        (21.104, 3.68, 1.62299),
        (-34.926, 1.3, 1.84666),
        (71.129, d5, None),  # 5
        (98.063, 1.0, 1.834),
        (13.481, 2.53, None),
        (-17.717, 1.1, 1.762),
        (19.466, 2.94, 1.84666),
        (-34.587, d10, None),  # 10
        (INF, 1.2, None),
        (-233.884, 1.94, 1.788),
        (-25.391, 1.09, None),
        (40.302, 2.74, 1.6968),
        (-18.763, 1.2, 1.6727),  # 15
        (-1222.568, d16, None),
        (-38.346, 1.22, 1.84666),
        (-20.374, 1.0, 1.691),
        (57.221, d19, None),
        (34.413, 5.15, 1.60311),  # 20
        (-25.255, 2.05, None),
        (-20.82, 1.24, 1.84666),
        (483.717, 17.69, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9829681B2/embodiment-1")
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
print(json.dumps(out))
