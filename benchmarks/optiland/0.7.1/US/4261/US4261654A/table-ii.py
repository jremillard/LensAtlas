"""US4261654A/table-ii: microscope objective, 11 elements, 1.8239 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.28311

ROWS = [  # radius, thickness, index
    (-18.867, 2.0, 1.622896),  # 1
    (3.79, 4.0, 1.784443),
    (5.0, 1.37, None),
    (-11.9, 3.3, 1.723254),
    (-4.6, 1.0, 1.698749),  # 5
    (-7.19, 0.1, None),
    (5.94, 3.5, 1.433843),
    (-3.92, 1.0, 1.781607),
    (115.2, 0.98, None),
    (11.295, 4.0, 1.433843),  # 10
    (-3.79, 1.1, 1.761555),
    (-5.187, 0.3, None),
    (4.515, 3.34, 1.433843),
    (-4.73, 0.55, 1.607286),
    (153.375, 0.05, None),  # 15
    (1.693, 1.81, 1.781607),
    (1.659, 0.48953, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4261654A/table-ii")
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
