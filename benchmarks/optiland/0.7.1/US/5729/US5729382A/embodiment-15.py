"""US5729382A/embodiment-15: eyepiece, 7 elements, 41.67 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.20874

ROWS = [  # radius, thickness, index
    (INF, 32.0, None),  # 1: stop
    (-393.39352, 10.0, 1.48749),
    (1065.13991, 3.0, None),
    (53.43526, 8.364285, 1.72916),
    (-188.98746, 9.339455, None),  # 5
    (-30.8101, 4.0, 1.76182),
    (821.18509, 18.908563, 1.816),
    (-44.36187, 11.349575, None),
    (96.37447, 9.255946, 1.85026),
    (-123.37158, 0.5, None),  # 10
    (29.92467, 15.282176, 1.48749),
    (-38.30857, 3.0, 1.84666),
    (34.06918, 9.99989, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5729382A/embodiment-15")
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
