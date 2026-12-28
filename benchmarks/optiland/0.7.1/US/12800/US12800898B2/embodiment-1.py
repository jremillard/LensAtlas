"""US12800898B2/embodiment-1: microscope objective, 18 elements, 9 mm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 15.3

ROWS = [  # radius, thickness, index
    (15.6, 4.334, 1.8042),  # 1
    (-50.214, 0.0, None),
    (-50.214, 1.4, 1.5503),
    (14.894, 2.661, None),
    (-36.931, 1.4, 1.5928),  # 5
    (13.971, 3.624, None),
    (-10.741, 1.4, 1.4875),
    (15.632, 0.0, None),
    (15.632, 6.8, 1.437),
    (-10.006, 0.0, None),  # 10
    (-10.006, 1.5, 1.72),
    (-18.297, 0.2, None),
    (242.992, 3.973, 1.497),
    (-23.355, 0.1, None),
    (INF, 0.1, None),  # 15
    (38.797, 7.051, 1.437),
    (-15.621, 0.0, None),
    (-15.621, 1.8, 1.6968),
    (-102.471, 0.627, None),
    (46.782, 5.138, 1.437),  # 20
    (-30.592, 0.651, None),
    (30.669, 5.353, 1.437),
    (-28.098, 0.0, None),
    (-28.098, 1.8, 1.7725),
    (71.892, 0.2, None),  # 25
    (18.017, 4.218, 1.497),
    (848.901, 0.2, None),
    (11.563, 5.674, 1.497),
    (-27.466, 0.0, None),
    (-27.466, 1.4, 1.7995),  # 30
    (28.757, 0.0, None),
    (28.757, 2.3, 1.5503),
    (-71.927, 0.2, None),
    (7.737, 3.064, 1.9004),
    (-20.054, 0.0, None),  # 35
    (-20.054, 1.4, 1.8042),
    (4.892, 1.08, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12800898B2/embodiment-1")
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
