"""US6747804B2/numerical-example-3: microscope objective, 17 elements, 1.8 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.04

ROWS = [  # radius, thickness, index
    (6.3179, 3.1811, 1.74951),  # 1
    (41.8846, 3.9078, 1.6779),
    (2.3836, 1.8441, None),
    (-2.0026, 0.8271, 1.6134),
    (79.3151, 0.8087, None),  # 5
    (-13.1075, 0.9191, 1.6134),
    (25.7035, 4.01, 1.497),
    (-4.5, 0.1, None),
    (-21.1248, 0.8, 1.51633),
    (6.7842, 4.9518, 1.43875),  # 10
    (-8.7339, 0.0951, None),
    (254.561, 1.1839, 1.741),
    (25.6719, 4.1862, 1.43875),
    (-6.7728, 1.2952, 1.741),
    (-20.7027, 0.1994, None),  # 15
    (18.3157, 2.7796, 1.43875),
    (-50.2046, 0.1, None),
    (10.8485, 4.799, 1.43875),
    (-19.1643, 1.0, 1.741),
    (8.4952, 4.811, 1.43875),  # 20
    (-12.2913, 0.1, None),
    (5.926, 3.7327, 1.43875),
    (70.9829, 0.1081, None),
    (2.4628, 2.8, 1.755),
    (1.566, 0.5, 1.51633),  # 25
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6747804B2/numerical-example-3")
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
