"""Camera lens, 6 elements, 27.9 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (INF, 4.2721, 1.51633),  # 1
    (INF, 3.2856, None),
    (57.2253, 5.223, 1.713),
    (-446.6081, 5.1008, None),
    (130.8937, 2.9908, 1.6968),  # 5
    (13.4813, 21.0146, None),
    (74.6434, 16.9643, 1.79952),
    (-34.0508, 1.2924, None),
    (INF, 6.212, None),
    (-19.7696, 2.0125, 1.78472),  # 10
    (42.5642, 1.9256, None),
    (336.0194, 2.9341, 1.62299),
    (-25.2033, 0.3546, None),
    (109.0885, 3.8116, 1.6223),
    (-24.7665, 46.53812, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5001510A/embodiment-2")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
