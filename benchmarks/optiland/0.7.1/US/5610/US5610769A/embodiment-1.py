"""US5610769A/embodiment-1: telephoto lens, 10 elements, 588 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17  # the stop is 30 behind it, no result depends on that
EPD = 588 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (199.668, 19.8, (1.49782, 82.5)),  # 1
    (-903.941, 4.2, None),
    (211.663, 18.7, (1.49782, 82.5)),
    (-554.241, 3.0, None),
    (-496.574, 7.7, (1.79631, 40.9)),  # 5
    (434.77, 45.5, None),
    (165.33, 5.5, (1.713, 53.9)),
    (78.881, 17.2, (1.59319, 67.9)),
    (360.129, 68.84, None),
    (8715.646, 4.3, (1.77279, 49.5)),  # 10
    (80.539, 8.4, None),
    (-95.423, 7.0, (1.80518, 25.4)),
    (-47.614, 4.0, (1.7481, 52.3)),
    (-162.956, 20.09, None),
    (959.581, 7.5, (1.49782, 82.5)),  # 15
    (-73.323, 5.0, (1.80458, 25.5)),
    (-94.745, 207.25, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5610769A/embodiment-1")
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
