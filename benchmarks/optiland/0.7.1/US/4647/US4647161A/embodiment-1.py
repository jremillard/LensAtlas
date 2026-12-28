"""US4647161A/embodiment-1: camera lens, 6 elements, 15.957 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 15.957 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (48.23, 1.33, (1.62041, 60.33)),  # 1
    (18.18, 11.83, None),
    (120, 1.7, (1.63854, 55.42)),
    (13.3, 17.8, None),
    (15.3, 3.2, (1.65446, 33.65)),  # 5
    (70, 8.6, None),
    (INF, 2.26, None),  # 7: stop
    (47, 3.5, (1.5168, 64.17)),
    (-8.34, 1.55, (1.80518, 25.43)),
    (-22.8, 0.1, None),  # 10
    (-35.7, 1.5, (1.6727, 32.21)),
    (-24, 36.9697, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4647161A/embodiment-1")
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
