"""Zoom lens, 10 elements, 36 to 102 mm, f/2.55 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (21.94, 7.104355),
    2: (8.677, 16.95417),
    3: (0.8, 33.52509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.852202, -1.07034e-05, -5.05001e-08, -9.70392e-11, 6.86186e-14),
    17: (-0.312935, 6.67373e-07, 6.5676e-08, -6.45361e-10, 1.9994e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (-60.769, 1.0, 1.835),  # 1
        (34.347, 0.903, None),
        (36.154, 4.212, 1.84666),
        (196.627, d4, None),
        (21.286, 8.775, 1.59551),  # 5
        (-43.099, 0.8, 1.788),
        (-121.542, 0.1, None),
        (24.645, 3.429, 1.56732),
        (-457.413, 0.68, None),
        (-84.079, 1.0, 1.84666),  # 10
        (18.556, 8.919, 1.497),
        (-36.681, 1.0, None),
        (INF, 11.791, None),
        (-90.418, 5.902, 1.84666),
        (-12.365, 1.0, 1.883),  # 15
        (-94.1, 5.297, None),
        (-12.796, 1.0, 1.755),
        (-32.878, d18, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-26")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
