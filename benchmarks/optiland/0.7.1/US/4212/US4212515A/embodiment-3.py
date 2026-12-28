"""US4212515A/embodiment-3: microscope objective, 7 elements, 1 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.3

ROWS = [  # radius, thickness, index
    (-1.0544, 0.315, 1.68065),  # 1
    (-2.3931, 0.5732, 1.618),
    (-2.1991, 0.0382, None),
    (3.7216, 0.3057, 1.4925),
    (-3.5894, 3.197, None),  # 5
    (2.1415, 0.3189, 1.48656),
    (-1.3626, 0.1172, 1.74077),
    (-6.2374, 0.0102, None),
    (0.9778, 0.2135, 1.48656),
    (8.5516, 0.0115, None),  # 10
    (0.7942, 0.7056, 1.757),
    (0.3806, 0.2356, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4212515A/embodiment-3")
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
