"""US5557473A/embodiment-1: camera lens, 6 elements, 28.6 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 28.6 / 2.86

ROWS = [  # radius, thickness, (index, Abbe number)
    (64.716, 4.1, (1.62374, 47.1)),  # 1
    (611.391, 0.2, None),
    (91.78, 2.0, (1.64, 60)),
    (14.852, 19.99, None),
    (INF, 1.1, None),  # 5
    (27.266, 8.99, (1.79668, 45.4)),
    (-66.939, 1.5, None),
    (INF, 3.5, None),  # 8: stop
    (-24.961, 2.0, (1.80458, 25.5)),
    (37.892, 1.2, None),  # 10
    (-48.991, 2.0, (1.713, 54)),
    (-21.07, 0.1, None),
    (127.85, 2.6, (1.7481, 52.3)),
    (-31.25, 38.05, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5557473A/embodiment-1")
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
