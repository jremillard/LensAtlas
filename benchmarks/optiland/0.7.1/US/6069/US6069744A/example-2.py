"""US6069744A/example-2: microscope objective, 16 elements, 1.2 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.68

ROWS = [  # radius, thickness, index
    (-6.5, 0.5, 1.7432),  # 1
    (2.7982, 2.0, 1.64769),
    (-4.0956, 2.8505, None),
    (-3.2932, 0.5, 1.51633),
    (5.3104, 4.8885, None),  # 5
    (-3.5169, 2.1354, 1.762),
    (12.4726, 6.4427, 1.72151),
    (-8.0306, 3.6022, None),
    (-34.654, 1.1677, 1.74),
    (19.3649, 8.5, 1.43875),  # 10
    (-8.58, 1.4, 1.6445),
    (-18.8585, 0.2, None),
    (36.8545, 5.2, 1.43875),
    (-22.6857, 0.2, None),
    (347.6269, 2.0, 1.6134),  # 15
    (17.2702, 6.8, 1.43875),
    (-52.4287, 0.2, None),
    (18.7294, 6.8, 1.43875),
    (-26.0889, 2.2, 1.6134),
    (14.3661, 6.4, 1.43875),  # 20
    (-41.7692, 0.2, None),
    (16.0649, 2.7, 1.834),
    (25.3109, 0.2, None),
    (9.2834, 3.0, 1.834),
    (16.5034, 7.98, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6069744A/example-2")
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
