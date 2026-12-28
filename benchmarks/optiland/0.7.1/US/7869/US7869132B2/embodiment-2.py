"""US7869132B2/embodiment-2: microscope objective, 13 elements, 7.1693 mm, NA 1.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15.0554

ROWS = [  # radius, thickness, index
    (11.2539, 3.0, 1.673),  # 1
    (13.0019, 10.8562, None),
    (9.7277, 2.2, 1.48749),
    (7.713, 4.7658, None),
    (-5.6752, 2.2, 1.7725),  # 5
    (-50.0, 10.7922, 1.497),
    (-10.7404, 0.27, None),
    (28.5245, 1.9, 1.741),
    (15.0043, 9.7419, 1.43875),
    (-13.9356, 1.9, 1.673),  # 10
    (-35.016, 0.47, None),
    (18.4144, 9.804, 1.43875),
    (-15.1216, 1.9, 1.673),
    (-382.5801, 3.2954, 1.497),
    (-27.4292, 0.8091, None),  # 15
    (13.4012, 4.4573, 1.56907),
    (36.4575, 0.3662, None),
    (7.4259, 5.4888, 1.7725),
    (11.7569, 1.5, 1.45847),
    (INF, 1.716, 1.33422),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US7869132B2/embodiment-2")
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
