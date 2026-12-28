"""US3467462A/example-1: camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.9, 5.0, (1.5163, 64)),  # 1
    (-796.43, 3.0, None),
    (-117, 1.5, (1.7174, 29.5)),
    (86.77, 0.2, None),
    (26.6, 4.0, (1.5163, 64)),  # 5
    (46.32, 20.0, None),
    (52, 4.0, (1.6034, 38)),
    (-751.74, 1.0, None),
    (INF, 10.0, None),  # 9: stop
    (-18, 1.0, (1.5111, 60.5)),  # 10
    (-58.21, 40.16, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3467462A/example-1")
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
