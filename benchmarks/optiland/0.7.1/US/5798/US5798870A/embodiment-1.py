"""US5798870A/embodiment-1: microscope objective, 8 elements, 10 mm, NA 0.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius, thickness, index
    (-11.5001, 2.1, 1.5014),  # 1
    (12.5, 3.45, 1.6034),
    (-27.893, 14.35, None),
    (213.923, 5.95, 1.4339),
    (-11.5001, 1.3, 1.6889),  # 5
    (-28.89, 0.9, None),
    (41.984, 1.5, 1.6034),
    (16.7003, 5.7, 1.4339),
    (-30.946, 0.85, None),
    (13.8449, 6.05, 1.4978),  # 10
    (299.947, 0.25, None),
    (9.3534, 9.8, 1.5638),
    (4.8011, 1.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5798870A/embodiment-1")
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
