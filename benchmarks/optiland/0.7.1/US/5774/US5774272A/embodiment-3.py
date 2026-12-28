"""US5774272A/embodiment-3: microscope objective, 7 elements, 100 mm, NA 0.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius, thickness, index
    (26.602, 5.0, 1.43385),  # 1
    (-41.591, 1.3, 1.713),
    (308.98, 0.1, None),
    (20.254, 3.5, 1.49782),
    (112.38, 5.5, None),  # 5
    (16.113, 4.5, 1.49782),
    (INF, 5.5, 1.552),
    (8.158, 8.5, None),
    (-7.229, 2.5, 1.64006),
    (-71.787, 14.8, None),  # 10
    (47.216, 3.2, 1.72342),
    (-29.548, 8.88, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5774272A/embodiment-3")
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


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
