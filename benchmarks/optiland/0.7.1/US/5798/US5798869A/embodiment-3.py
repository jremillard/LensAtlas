"""US5798869A/embodiment-3: microscope objective, 13 elements, 5 mm, NA 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 10

ROWS = [  # radius, thickness, index
    (-11.386, 5.0, 1.56384),  # 1
    (17.707, 6.0, 1.68893),
    (-26.604, 12.4, None),
    (-563.685, 1.8, 1.60342),
    (17.653, 6.7, 1.43385),  # 5
    (-13.649, 1.3, 1.60342),
    (-40.212, 0.1, None),
    (28.734, 5.0, 1.43385),
    (-25.052, 1.0, 1.552),
    (44.231, 3.8, 1.49782),  # 10
    (-38.463, 0.1, None),
    (16.874, 5.7, 1.43385),
    (-19.412, 1.5, 1.60342),
    (-108.446, 0.15, None),
    (8.641, 4.0, 1.49782),  # 15
    (24.557, 0.2, None),
    (5.584, 6.0, 1.77073),
    (1.031, 0.65, 1.51823),
    (INF, 0.1713, 1.51536),
    (INF, 0.17, 1.523),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5798869A/embodiment-3")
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
