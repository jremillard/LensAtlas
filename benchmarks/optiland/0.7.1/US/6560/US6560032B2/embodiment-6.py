"""US6560032B2/embodiment-6: microscope objective, 6 elements, 15.75 mm, NA 0.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 12.6

ROWS = [  # radius, thickness, index
    (74.9246, 2.8903, 1.43389),  # 1
    (-13.6624, 1.7142, 1.61659),
    (-35.862, 0.4782, None),
    (15.9497, 2.8006, 1.48749),
    (60.0985, 19.9995, None),  # 5
    (7.0917, 3.0035, 1.43389),
    (-9.4752, 0.6899, 1.57957),
    (-67.4687, 0.0821, None),
    (5.8244, 3.8022, 1.61659),
    (3.568, 0.503, None),  # 10
    (INF, 1.0016, 1.50378),
    (INF, 0.261, 1.51548),
    (INF, 0.17, 1.523),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6560032B2/embodiment-6")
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
