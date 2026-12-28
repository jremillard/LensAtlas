"""US5920432A/embodiment-2: microscope objective, 10 elements, 10 mm, NA 0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 15

ROWS = [  # radius, thickness, index
    (-14.178, 2.55, 1.48749),  # 1
    (22.032, 4.75, 1.57501),
    (-25.289, 16.3, None),
    (INF, 3.9, 1.48563),
    (-20.659, 1.0, 1.57501),  # 5
    (23.972, 5.3, 1.43388),
    (-34.552, 0.2, None),
    (21.475, 7.1, 1.43388),
    (-19.711, 1.0, 1.62044),
    (-160.96, 1.85, None),  # 10
    (16.144, 4.5, 1.48563),
    (199.845, 2.7, None),
    (7.402, 3.9, 1.603),
    (13.538, 5.0, 1.45847),
    (5.827, 1.427, None),  # 15
    (INF, 0.17, 1.52216),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5920432A/embodiment-2")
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
