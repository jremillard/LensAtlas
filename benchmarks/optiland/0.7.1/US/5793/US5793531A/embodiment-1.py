"""Zoom lens, 16 elements, 51.398 to 97.001 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d24, d30
    1: (23.44, 8.9961, 18.4119, 38.050888),
    2: (9.9471, 11.2133, 14.7629, 52.977746),
    3: (1.5969, 14.5035, 2.3738, 70.430456),
}


def rows(d10, d20, d24, d30):
    """Surfaces 1 to 30: radius, thickness, index."""
    return [
        (85.1201, 2.4, 1.56384),  # 1
        (44.1926, 6.2015, None),
        (132.45366, 6.4078, 1.80384),
        (-177.3884, 6.509, None),
        (370.0285, 2.0, 1.79668),  # 5
        (41.0081, 14.1705, None),
        (-37.4824, 1.8, 1.48749),
        (-387.017, 0.1, None),
        (90.2587, 2.9464, 1.86074),
        (248.8498, d10, None),  # 10
        (306.452, 3.9535, 1.48749),
        (-84.3103, 0.1, None),
        (58.2272, 2.0, 1.80458),
        (39.6512, 6.3123, 1.48749),
        (-154.0806, 0.1, None),  # 15
        (46.8104, 10.457, 1.48749),
        (-51.1195, 1.8, 1.80458),
        (238.8114, 0.1, None),
        (82.5743, 2.4888, 1.58144),
        (163.6888, d20, None),  # 20
        (INF, 2.0, None),
        (-533.2237, 3.8739, 1.86074),
        (-40.3229, 2.9772, 1.58913),
        (32.1246, d24, None),
        (46.8185, 5.9217, 1.60311),  # 25
        (-55.1505, 2.323, None),
        (75.8824, 2.7158, 1.60717),
        (228.0132, 4.5934, None),
        (-41.4005, 1.8, 1.80458),
        (-812.6967, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793531A/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
