"""US5739958A/embodiment-7: microscope objective, 13 elements, 3 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius, thickness, index
    (96.2784, 2.0, 1.80518),  # 1
    (-4.389, 1.0, 1.6765),
    (8.7565, 3.5523, None),
    (-2.8095, 3.1409, 1.50847),
    (8.3944, 6.4526, 1.497),  # 5
    (-7.033, 0.2, None),
    (23.3004, 1.0, 1.7865),
    (9.4265, 4.8, 1.43875),
    (-10.6729, 1.5, None),
    (-10.3141, 1.1, 1.6134),  # 10
    (-18.8671, 1.985, None),
    (15.8673, 3.3, 1.497),
    (-28.9861, 1.0, 1.6134),
    (17.5712, 2.7, 1.43875),
    (-95.4796, 2.4631, None),  # 15
    (8.9897, 4.5, 1.43875),
    (-15.9784, 1.0, 1.6445),
    (-61.8844, 0.2, None),
    (5.4525, 2.0003, 1.7865),
    (11.6223, 3.28, None),  # 20
    (INF, 1.2, 1.59108),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739958A/embodiment-7")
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
