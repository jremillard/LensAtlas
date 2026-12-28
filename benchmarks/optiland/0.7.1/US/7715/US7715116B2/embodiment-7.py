"""US7715116B2/embodiment-7: telephoto lens, 8 elements, 291 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 291 / 4.1

ROWS = [  # radius, thickness, (index, Abbe number)
    (145.383, 8.0, (1.48749, 70.2)),  # 1
    (2212.492, 0.5, None),
    (84.98, 12.52, (1.43875, 95)),
    (-334.381, 2.23, None),
    (-375.882, 5.0, (1.8, 44.1)),  # 5
    (342.663, 54.85, None),
    (44.773, 2.3, (1.79952, 41.3)),
    (28.743, 9.32, (1.497, 81.6)),
    (577.155, 3.5, None),
    (INF, 3.5, None),  # 10: stop
    (240.82, 6.3, (1.80518, 25.4)),
    (-70.504, 2.8, (1.7426, 44.4)),
    (32.934, 56.96, None),
    (-44.149, 3.5, (1.69883, 29.6)),
    (-38.307, 56.93, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7715116B2/embodiment-7")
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
