"""US5323270A/embodiment-5: camera lens, 9 elements, 588 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 588 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 5.0, (1.5168, 64.1)),  # 1
    (INF, 1.2, None),
    (201.438, 18.0, (1.49782, 82.6)),
    (-1821.902, 0.9, None),
    (201.189, 19.0, (1.49782, 82.6)),  # 5
    (-794.165, 6.6, None),
    (-627.182, 7.0, (1.75692, 31.7)),
    (551.955, 103.43, None),
    (101.17, 5.0, (1.713, 54)),
    (49.452, 13.0, (1.59319, 67.9)),  # 10
    (145.498, 7.2137, None),
    (-90000, 7.0, (1.80518, 25.4)),
    (-122.159, 3.3, (1.713, 54)),
    (110.402, 6.9, None),  # 14: stop
    (-1527.933, 3.3, (1.6935, 53.8)),  # 15
    (130.26, 17.8751, None),
    (218.27, 7.0, (1.49782, 82.6)),
    (-187.896, 65.2, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 135.31, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5323270A/embodiment-5")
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
