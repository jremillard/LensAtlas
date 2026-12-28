"""US5191473A/example-3: microscope objective, 8 elements, 15.71 mm, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.426

ROWS = [  # radius, thickness, index
    (130.308, 2.74, 1.85),  # 1
    (-64.411, 0.15, None),
    (9.877, 4.15, 1.497),
    (-11.917, 1.5, 1.527),
    (5.282, 5.56, None),  # 5
    (-6.82, 1.5, 1.508),
    (12.158, 5.8, 1.497),
    (-9.768, 0.15, None),
    (29.392, 6.76, 1.569),
    (-15.296, 0.55, None),  # 10
    (15.107, 5.29, 1.497),
    (-12.279, 3.0, 1.749),
    (103.185, 10.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5191473A/example-3")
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
