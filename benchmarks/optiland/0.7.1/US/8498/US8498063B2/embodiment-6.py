"""Camera lens, 9 elements, 84.91 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (81.884, 9.139, 1.497),  # 1
    (-409.475, 0.1, None),
    (55.174, 8.08, 1.497),
    (237.497, 0.1, None),
    (42.538, 8.224, 1.8042),  # 5
    (124.196, 1.292, None),
    (249.198, 2.5, 1.74077),
    (32.635, 8.499, None),
    (-1077.765, 1.5, 1.6968),
    (43.949, 16.995, None),  # 10
    (INF, 2.952, None),
    (2189.56, 1.5, 1.54814),
    (58.441, 5.58, None),
    (49.675, 5.148, 1.834),
    (-88.946, 9.889, None),  # 15
    (53.063, 4.5, 1.8042),
    (-140.138, 0.948, None),
    (-63.044, 1.3, 1.84666),
    (77.185, 19.225, None),
    (INF, 2.8, 1.5168),  # 20
    (INF, 0.525, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8498063B2/embodiment-6")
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
