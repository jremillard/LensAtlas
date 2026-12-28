"""US5774272A/embodiment-2: microscope objective, 8 elements, 100 mm, NA 0.1. Optiland 0.7.1.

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
    (24.73, 4.8, 1.49782),  # 1
    (-72.103, 1.2, 1.6968),
    (228.517, 0.1, None),
    (25.292, 3.3, 1.49782),
    (52.921, 0.1, None),  # 5
    (15.019, 4.2, 1.49782),
    (101.36, 2.5, 1.69911),
    (-66.431, 4.3, 1.67163),
    (9.101, 14.0, None),
    (-8.787, 2.3, 1.64006),  # 10
    (-58.239, 15.0, None),
    (55.982, 3.2, 1.72342),
    (-29.597, 9.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5774272A/embodiment-2")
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
