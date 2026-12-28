"""US3738736A/example-3: camera lens, 7 elements, 100 mm, f/1.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (125.969, 10.85, (1.79631, 40.8)),  # 1
    (968.992, 0.19, None),
    (56.202, 15.5, (1.76684, 46.6)),
    (115.31, 2.91, None),
    (155.039, 2.91, (1.68893, 31.1)),  # 5
    (35.754, 18.02, None),
    (INF, 16.48, None),  # 7: stop
    (-35.601, 2.13, (1.7552, 27.5)),
    (INF, 16.67, (1.77279, 49.5)),
    (-57.171, 0.19, None),  # 10
    (-237.5, 11.82, (1.713, 53.9)),
    (-67.054, 0.19, None),
    (176.357, 6.4, (1.76684, 46.6)),
    (-416.759, 74.2, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3738736A/example-3")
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
