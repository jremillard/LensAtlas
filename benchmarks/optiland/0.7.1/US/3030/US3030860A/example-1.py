"""US3030860A/example-1: camera lens, 6 elements, 10 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 10 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 2.205, (1.517, 64.5)),  # 1
    (20.35, 14.928, None),
    (67.25, 2.756, (1.617, 36.6)),
    (-67.25, 7.717, None),
    (6.39, 1.157, (1.517, 64.5)),  # 5
    (-38.14, 0.066, None),
    (4.18, 1.025, (1.541, 59.9)),
    (5.31, 0.766, None),
    (-33.52, 0.259, (1.649, 33.8)),
    (3.74, 1.876, None),  # 10
    (INF, 1.9, None),  # 11: stop
    (13.59, 0.937, (1.517, 64.5)),
    (-7.82, 8.87, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3030860A/example-1")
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
