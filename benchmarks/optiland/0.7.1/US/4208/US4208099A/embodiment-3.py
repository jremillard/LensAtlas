"""US4208099A/embodiment-3: microscope objective, 8 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (-1.1849, 0.3432, 1.61484),  # 1
    (-6.4511, 0.945, 1.72342),
    (-1.9127, 3.9883, None),
    (3.4057, 0.6328, 1.4925),
    (-2.234, 0.2434, 1.80518),  # 5
    (276.8809, 0.0341, None),
    (2.6818, 0.8951, 1.4925),
    (-1.7252, 0.2779, 1.5213),
    (38.5954, 0.0243, None),
    (1.6253, 0.6459, 1.4925),  # 10
    (14.0057, 0.0243, None),
    (1.0096, 1.0492, 1.78472),
    (0.5898, 0.1638, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4208099A/embodiment-3")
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
