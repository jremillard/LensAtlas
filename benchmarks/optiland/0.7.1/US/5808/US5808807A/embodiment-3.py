"""US5808807A/embodiment-3: microscope objective, 6 elements, 10 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8

ROWS = [  # radius, thickness, index
    (31.923, 2.6, 1.5517),  # 1
    (-15.195, 2.2, 1.744),
    (-184.417, 26.016, None),
    (13.6, 2.5, 1.744),
    (-107.358, 1.5, 1.8046),  # 5
    (6.791, 2.5, 1.6332),
    (-37.177, 0.1, None),
    (5.045, 6.0, 1.744),
    (3.743, 1.12, None),
    (INF, 0.17, 1.5222),  # 10
    (INF, 0.09945, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5808807A/embodiment-3")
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
