"""US12189107B2/example-1: microscope scan lens, 11 elements, 60 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 7.50535

ROWS = [  # radius, thickness, index
    (INF, 49.6, None),  # 1
    (-24.993, 10.0, 1.5168),
    (-139.937, 10.0, 1.49782),
    (-48.433, 0.2, None),
    (-133.208, 6.55, 1.48749),  # 5
    (-63.122, 0.2, None),
    (183.869, 10.0, 1.49782),
    (-65.464, 2.7, None),
    (162.003, 11.3, 1.456),
    (-53.812, 2.7, 1.720467),  # 10
    (INF, 0.2, None),
    (67.221, 8.15, 1.59319),
    (-349.437, 0.2, None),
    (49.863, 6.3, 1.808095),
    (400.638, 3.25, 1.738),  # 15
    (25.831, 2.0, None),
    (26.049, 13.65, 1.456),
    (-57.14, 2.25, 1.64),
    (31.799, 30.2711, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12189107B2/example-1")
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
