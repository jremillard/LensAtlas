"""US6853484B2/embodiment-12: microscope relay lens, 5 elements, 75.355 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9.41964

ROWS = [  # radius, thickness, index
    (INF, 19.51, None),  # 1
    (-17.412, 6.237, 1.6668),
    (68.007, 1.984, None),
    (186.835, 12.0, 1.497),
    (-27.475, 5.338, None),  # 5
    (-65.184, 8.384, 1.69895),
    (6455.163, 12.0, 1.71999),
    (-56.655, 2.554, None),
    (82.158, 12.0, 1.497),
    (-121.624, 159.616, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6853484B2/embodiment-12")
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
