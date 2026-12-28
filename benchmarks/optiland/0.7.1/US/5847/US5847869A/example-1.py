"""US5847869A/example-1: microscope relay lens, 6 elements, 90.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 11.324

ROWS = [  # radius, thickness, index
    (25.434, 5.0, 1.804109),  # 1
    (INF, 7.0, 1.625882),
    (52.116, 29.9, None),
    (-8.994, 1.0, 1.748099),
    (INF, 4.5, 1.69895),  # 5
    (-13.623, 12.7, None),
    (51.413, 1.0, 1.784702),
    (15.953, 5.0, 1.620409),
    (-25.211, -18.22882, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5847869A/example-1")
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
