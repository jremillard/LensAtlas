"""Projection lens for a liquid crystal projector, 6 elements, 157 to 163.2 mm, F/6.8. Optiland 0.7.1.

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

POSITIONS = {  # d2, d4
    1: (2.43829, 5.56399),
    2: (2.08678, 5.36378),
    3: (1.45648, 4.96682),
    4: (1.08208, 4.6731),
    5: (0.65608, 4.34316),
    6: (0.52613, 4.23455),
    7: (0.53906, 4.18582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.796023, 2.91669e-08, 1.6981e-12, -1.97023e-17, 2.27359e-21),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (38.0, 6.902461, 1.744),  # 1
        (228.6, d2, None),
        (417.45, 2.0, 1.744),
        (35.49, d4, None),
        (INF, 0.16769, None),  # 5
        (91.6, 3.181673, 1.7552),
        (378.06, 1.322511, None),
        (-99.8, 2.920215, 1.7552),
        (72.58, 15.165019, 1.65844),
        (-73.33, 138.0, None),  # 10
        (INF, 2.0, 1.491),
        (-76.33914, 27.0, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5699195A/table-1")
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
print(json.dumps(out))
