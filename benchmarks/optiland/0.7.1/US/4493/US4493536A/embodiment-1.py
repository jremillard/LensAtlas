"""US4493536A/embodiment-1: camera lens, 5 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (155.59, 5.99, (1.78831, 47.32)),  # 1
    (64.39, 76.21, None),
    (108.09, 28.05, (1.805, 44.53)),
    (-220, 7.307, None),
    (INF, 21.713, None),  # 5: stop
    (-61.66, 15.51, (1.75, 25.14)),
    (214.66, 2.85, None),
    (-283.61, 7.43, (1.7725, 49.77)),
    (-67.86, 0.3, None),
    (-1780.44, 7.42, (1.6968, 56.47)),  # 10
    (-110.34, 127.68, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4493536A/embodiment-1")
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
