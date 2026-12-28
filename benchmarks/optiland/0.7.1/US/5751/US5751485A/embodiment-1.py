"""US5751485A/embodiment-1: camera lens, 8 elements, 60 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6  # the stop is behind it, no result depends on that
EPD = 60 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (70.8774, 2.8, (1.76684, 46.79)),  # 1
    (-205.2345, 0.1, None),
    (17.8517, 3.5, (1.717, 48.06)),
    (35.801, 1.0, None),
    (93.5847, 1.2, (1.62588, 35.7)),  # 5
    (15.502, 6.04963, None),  # 6: stop
    (-23.4716, 1.2, (1.69895, 30.05)),
    (120.028, 9.0, (1.713, 53.89)),
    (-28.6509, 0.2, None),
    (312.7704, 2.8, (1.76684, 46.79)),  # 10
    (-60.9477, 1.23344, None),
    (280.3072, 4.2, (1.64831, 33.75)),
    (-38.6396, 1.5, None),
    (-36.7728, 1.5, (1.79631, 40.9)),
    (192.9172, 39.38439, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5751485A/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
