"""US5191473A/example-2: microscope objective, 8 elements, 16 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.6

ROWS = [  # radius, thickness, index
    (59.296, 2.95, 1.497),  # 1
    (-34.676, 0.15, None),
    (11.158, 4.1, 1.497),
    (-10.446, 3.0, 1.549),
    (5.251, 5.26, None),  # 5
    (-6.556, 1.5, 1.498),
    (8.021, 5.83, 1.497),
    (-9.683, 0.78, None),
    (36.859, 4.24, 1.569),
    (-14.718, 0.37, None),  # 10
    (15.281, 5.23, 1.497),
    (-12.545, 2.82, 1.743),
    (360.232, 11.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5191473A/example-2")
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
