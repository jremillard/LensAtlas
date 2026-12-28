"""US5708531A/lens-1: microscope objective, 7 elements, 1 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius, thickness, index
    (1.231, 0.29, 1.43388),  # 1
    (-0.77, 0.15, 1.57501),
    (-0.567, 0.06, 1.54739),
    (-4.095, 1.38, None),
    (0.663, 0.21, 1.49782),  # 5
    (-1.008, 0.06, 1.62004),
    (-24.719, 0.1, None),
    (0.428, 0.32, 1.49782),
    (-2.234, 0.16, 1.60342),
    (0.313, 0.02, None),  # 10
    (INF, 0.03, 1.45847),
    (INF, -0.08399, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5708531A/lens-1")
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
