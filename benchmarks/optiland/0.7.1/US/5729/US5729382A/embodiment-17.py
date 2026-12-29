"""US5729382A/embodiment-17: eyepiece, 8 elements, 41.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.20869

ROWS = [  # radius, thickness, index
    (INF, 25.0, None),  # 1: stop
    (-998.78475, 6.0, 1.816),
    (320.83665, 4.150449, 1.84666),
    (868.10816, 3.0, None),
    (88.56845, 7.538481, 1.7495),  # 5
    (-48.63474, 3.097683, None),
    (-37.08448, 6.0, 1.84666),
    (INF, 60.0, 1.79952),
    (INF, 11.0, 1.72916),
    (-63.87457, 0.5, None),  # 10
    (58.80763, 10.838736, 1.62041),
    (-498.24996, 0.5, None),
    (33.10588, 16.542474, 1.6425),
    (-79.65138, 8.237983, 1.84666),
    (18.22809, 8.84728, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5729382A/embodiment-17")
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
