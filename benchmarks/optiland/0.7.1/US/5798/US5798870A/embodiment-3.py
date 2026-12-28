"""US5798870A/embodiment-3: microscope objective, 8 elements, 10 mm, NA 0.5. Optiland 0.7.1.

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
    (-11.9087, 1.55, 1.5268),  # 1
    (17.0491, 3.5, 1.6034),
    (-22.4254, 24.55, None),
    (-166.52, 1.2, 1.6727),
    (23.5021, 3.8, 1.4339),  # 5
    (-23.5021, 0.2, None),
    (23.5021, 3.8, 1.4339),
    (-23.5021, 1.5, 1.6034),
    (-99.141, 0.2, None),
    (13.817, 4.95, 1.4978),  # 10
    (63.39, 0.4, None),
    (9.25, 10.0, 1.5638),
    (4.9107, 2.1, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5798870A/embodiment-3")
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
