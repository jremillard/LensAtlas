"""US4176912A/embodiment-3: microscope objective, 5 elements, 1 mm, NA 0.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.5

ROWS = [  # radius, thickness, index
    (0.7759, 0.1398, 1.6583),  # 1
    (-4.254, 0.0057, None),
    (0.5182, 0.1313, 1.618),
    (2.3395, 0.0075, None),
    (INF, 0.3424, 1.80518),  # 5
    (0.2106, 0.0542, None),
    (-0.3819, 0.345, 1.62041),
    (-0.4894, 0.0144, None),
    (0.4437, 0.0746, 1.6935),
    (-4.2548, 0.4312, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4176912A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
print(json.dumps(out))
