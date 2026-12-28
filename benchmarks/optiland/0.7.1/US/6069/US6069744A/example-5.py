"""US6069744A/example-5: microscope objective, 16 elements, 1.2 mm, NA 0.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.56

ROWS = [  # radius, thickness, index
    (-6.5, 0.5, 1.7432),  # 1
    (2.3996, 2.0, 1.64769),
    (-3.9682, 2.9474, None),
    (-3.537, 0.5, 1.51633),
    (6.3325, 4.6383, None),  # 5
    (-3.858, 2.3538, 1.83481),
    (-9.2424, 6.4929, 1.84666),
    (-7.5299, 3.6928, None),
    (-18.8951, 1.2645, 1.74),
    (12.6963, 8.5, 1.43875),  # 10
    (-7.2754, 1.4, 1.7185),
    (-18.6208, 0.2, None),
    (405.412, 5.2, 1.43875),
    (-15.3915, 0.2, None),
    (279.5065, 2.0, 1.6134),  # 15
    (15.2716, 6.8, 1.43875),
    (-39.5687, 0.2, None),
    (20.2299, 6.8, 1.43875),
    (-25.716, 2.2, 1.6134),
    (21.9873, 6.4, 1.43875),  # 20
    (-22.8457, 0.2, None),
    (20.0956, 2.7, 1.834),
    (40.5426, 0.2, None),
    (7.1454, 3.0, 1.834),
    (8.0159, 8.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6069744A/example-5")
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
