"""US3589798A/embodiment-2: fisheye lens, 10 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.5832, 0.13, (1.6204, 60.3)),  # 1
    (1.187, 0.4909, None),
    (2.4787, 0.12, (1.6176, 52.7)),
    (1.0464, 0.4784, None),
    (-2.7105, 0.1, (1.6205, 60.3)),  # 5
    (4.2057, 0.4701, (1.7495, 34.9)),
    (-3.229, 0.009, None),
    (2.1747, 0.4745, (1.733, 28.2)),
    (INF, 0.1, None),
    (INF, 0.0933, (1.5994, 40.8)),  # 10
    (INF, 0.0981, None),
    (INF, 0.2, None),  # 12: stop
    (-1.7075, 0.3381, (1.6214, 61.2)),
    (-0.6079, 0.1481, (1.733, 28.2)),
    (-1.3408, 0.009, None),  # 15
    (-8.0756, 0.085, (1.74, 37.5)),
    (1.6141, 0.395, (1.5688, 56)),
    (-2.045, 0.009, None),
    (3.3647, 0.285, (1.5168, 64.2)),
    (-3.5348, 2.27, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3589798A/embodiment-2")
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
