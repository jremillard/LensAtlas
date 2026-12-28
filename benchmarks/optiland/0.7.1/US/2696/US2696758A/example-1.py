"""US2696758A/example-1: camera lens, 6 elements, 100 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (341.16, 20.96, (1.6751, 32.3)),  # 1
    (2877.39, 1.06, None),
    (350.66, 5.24, (1.6204, 60.2)),
    (66.65, 111.46, None),
    (135.69, 15.72, (1.6204, 60.2)),  # 5
    (-323.65, 0.53, None),
    (72.7, 15.33, (1.6204, 60.2)),
    (197.31, 4.069, None),
    (INF, 5.711, None),  # 9: stop
    (-83.71, 2.22, (1.6287, 35.3)),  # 10
    (64.93, 7.03, None),
    (323.65, 8.9, (1.6204, 60.2)),
    (-54.08, 135.08, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2696758A/example-1")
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
