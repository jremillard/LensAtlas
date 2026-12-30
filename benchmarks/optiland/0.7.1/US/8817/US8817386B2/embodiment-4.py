"""Miniature camera lens, 4 elements, 3.84 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.22185, 0.304078, -0.25328, -0.131092, 0.493693, -0.909364, 0.0393711),
    2: (-10.0, -0.0113692, 0.107236, -0.991939, 2.24439, -3.84468, 2.83324),
    4: (0.0, 0.302758, -0.0489684, 0.164227, -1.91037, 5.33977, -4.3573),
    5: (1.0, 0.365117, -0.0957408, 0.62212, -1.06102, 1.87668, -0.858452),
    6: (-0.440695, -0.138098, -0.113477, 0.638811, -1.13162, 2.66762, -1.84926),
    7: (-0.83051, -0.0429841, 0.0818889, -0.362666, 0.689142, -0.23503, -0.0614585),
    8: (1.0, -0.130233, 0.037339, 0.00873228, -0.00617654, 0.00114837, -7.50108e-05),
    9: (-0.979463, -0.183464, 0.0778717, -0.0278686, 0.00666107, -0.000869224, 4.60516e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.23895, 0.479, 1.544),  # 1
    (-9.6886, -0.021, None),
    (INF, 0.078, None),
    (-3.8725, 0.25, 1.634),
    (7.579, 0.536, None),  # 5
    (-1.05447, 0.509, 1.544),
    (-0.95029, 0.782, None),
    (-50.0, 0.374, 1.535),
    (2.5774, 0.6, None),
    (INF, 0.2, 1.516),  # 10
    (INF, 0.46, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8817386B2/embodiment-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
