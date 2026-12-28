"""US5920432A/table-5: microscope objective, 11 elements, 5 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius, thickness, index
    (-12.914, 1.7, 1.48749),  # 1
    (10.834, 2.8, 1.60342),
    (-85.381, 19.503, None),
    (71.614, 1.134, 1.52682),
    (14.316, 7.6, 1.43385),  # 5
    (-8.23, 1.3, 1.552),
    (-43.833, 1.931, None),
    (19.121, 5.423, 1.48563),
    (-18.045, 1.0, 1.552),
    (-139.821, 0.2, None),  # 10
    (10.58, 6.5, 1.43385),
    (-16.839, 1.1, 1.57501),
    (99.348, 0.2, None),
    (7.748, 2.727, 1.56907),
    (14.391, 0.15, None),  # 15
    (3.704, 4.578, 1.45874),
    (3.752, 0.55, None),
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5920432A/table-5")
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
