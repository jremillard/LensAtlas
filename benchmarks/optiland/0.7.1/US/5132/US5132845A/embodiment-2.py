"""US5132845A/embodiment-2: microscope objective, 18 elements, 0.72 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.296

ROWS = [  # radius, thickness, index
    (-5.7289, 1.0, 1.74),  # 1
    (2.0084, 2.2, 1.56907),
    (-2.6413, 0.2, None),
    (-10.5477, 0.8, 1.883),
    (2.9645, 2.0129, None),  # 5
    (-43.9773, 1.8, 1.80518),
    (-3.8832, 0.7, 1.6968),
    (5.1142, 2.0, 1.80518),
    (-11.0011, 4.2413, None),
    (6.3929, 1.0, 1.74),  # 10
    (4.38, 1.8, None),
    (-5.7797, 0.9, 1.74),
    (-73.2428, 2.8, 1.56907),
    (-7.3827, 0.1, None),
    (52.6086, 3.6, 1.43875),  # 15
    (-7.0061, 1.0, 1.6134),
    (-12.3318, 0.5, None),
    (22.9686, 2.5, 1.56907),
    (-24.9602, 0.1, None),
    (10.4918, 2.6, 1.56907),  # 20
    (INF, 1.05, 1.74),
    (4.9232, 4.7, 1.43875),
    (49.239, 0.1, None),
    (10.0757, 4.52, 1.618),
    (-4.4754, 0.7, 1.6134),  # 25
    (-11.9043, 0.1, None),
    (1.9956, 1.6759, 1.755),
    (2.4339, 0.9, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5132845A/embodiment-2")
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
