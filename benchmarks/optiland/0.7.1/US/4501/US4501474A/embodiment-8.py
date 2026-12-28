"""US4501474A/embodiment-8: microscope objective, 8 elements, 0.837 mm, NA 0.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.11718

ROWS = [  # radius, thickness, index
    (0.1373, 0.0717, 1.497),  # 1
    (-0.1053, 0.014, 1.50048),
    (-2.7517, 0.0023, None),
    (0.0941, 0.0116, 1.74),
    (0.0522, 0.0408, 1.497),  # 5
    (0.0848, 0.0204, None),
    (-0.1147, 0.0116, 1.55963),
    (0.535, 0.048, 1.5927),
    (-0.2189, 0.0546, None),
    (0.2204, 0.0118, 1.6583),  # 10
    (0.0699, 0.1768, None),
    (-0.4461, 0.0329, 1.741),
    (-0.1393, 0.14765, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4501474A/embodiment-8")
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
