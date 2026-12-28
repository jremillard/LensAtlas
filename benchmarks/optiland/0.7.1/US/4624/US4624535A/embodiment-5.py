"""US4624535A/embodiment-5: microscope objective, 7 elements, 1 mm, NA 0.4. Optiland 0.7.1.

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
    (-0.768, 0.218, 1.6727),  # 1
    (11.121, 0.537, 1.51633),
    (-1.238, 0.41, None),
    (3.048, 0.345, 1.62364),
    (-2.328, 0.555, None),  # 5
    (2.365, 0.433, 1.497),
    (-1.108, 0.248, 1.7847),
    (25.552, 0.019, None),
    (0.84, 0.376, 1.60311),
    (4.383, 0.062, None),  # 10
    (0.379, 0.177, 1.60311),
    (0.245, 0.501, None),
    (INF, 0.021, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4624535A/embodiment-5")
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
