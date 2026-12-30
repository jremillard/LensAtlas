"""Camera lens, 8 elements, 3.47 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.17  # no value depends on it

ROWS = [  # radius, thickness, index
    (20.8776, 3.82, 1.803965),  # 1
    (55.5712, 0.2, None),
    (10.6699, 1.2, 1.83477),
    (5.4204, 2.61, None),
    (-81.5625, 1.2, 1.83477),  # 5
    (6.6715, 3.6, None),
    (-27.8214, 4.77, 1.846587),
    (-10.4965, 4.79, None),
    (INF, 0.28, None),
    (5.5157, 3.28, 1.574982),  # 10
    (-5.5157, 1.26, 1.846587),
    (6.8498, 0.43, None),
    (51.5053, 3.08, 1.754971),
    (-7.4585, 0.2, None),
    (9.9991, 2.93, 1.772469),  # 15
    (-65.9881, 2.0, None),
    (INF, 2.45, 1.516314),
    (INF, 1.89, None),
    (INF, -0.05283688, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493157B1/embodiment-1")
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
