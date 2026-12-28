"""US4146304A/embodiment-2: microscope objective, 5 elements, 1 mm, NA 0.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 0.26

ROWS = [  # radius, thickness, index
    (0.8206, 0.0361, 1.50378),  # 1
    (5.2782, 0.0035, None),
    (0.5126, 0.0829, 1.4925),
    (-0.5966, 0.0958, 1.60342),
    (0.9547, 0.3387, None),  # 5
    (1.472, 0.1292, 1.83481),
    (-0.7592, 0.1183, None),
    (-0.3113, 0.0351, 1.48749),
    (0.7588, 0.5115, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4146304A/embodiment-2")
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
