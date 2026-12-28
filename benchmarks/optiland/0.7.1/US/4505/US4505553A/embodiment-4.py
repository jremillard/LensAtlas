"""US4505553A/embodiment-4: microscope objective, 11 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.124999

ROWS = [  # radius, thickness, index
    (-2.5562, 2.3374, 1.6485),  # 1
    (2.2392, 1.3103, 1.74),
    (-12.2943, 0.1489, None),
    (-13.0934, 1.0542, 1.6968),
    (3.0616, 2.8059, 1.43389),  # 5
    (-2.3749, 0.5837, 1.64769),
    (-4.3154, 0.3693, None),
    (15.312, 1.1912, 1.43389),
    (-8.4523, 0.0596, None),
    (5.4721, 2.7397, 1.43389),  # 10
    (-3.2437, 0.6552, 1.65412),
    (3.9515, 2.1858, 1.6583),
    (-5.2616, 0.268, None),
    (4.08, 1.3763, 1.497),
    (7.1435, 0.0483, None),  # 15
    (1.055, 1.2691, 1.60311),
    (0.8641, 0.2734, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4505553A/embodiment-4")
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
