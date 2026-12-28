"""US5325234A/example-1: telephoto lens, 9 elements, 195 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 195 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (115.283, 7.51, (1.48749, 70.2)),  # 1
    (1503.159, 0.2, None),
    (54.297, 11.71, (1.497, 81.6)),
    (230.272, 2.24, None),
    (44.263, 8.97, (1.497, 81.6)),  # 5
    (99.345, 1.48, None),
    (168.332, 2.5, (1.60342, 38)),
    (31.986, 22.81, None),
    (84.712, 3.96, (1.48749, 70.2)),
    (272.962, 4.55, None),  # 10
    (INF, 0.0, None),  # 11: stop
    (1135.179, 5.16, (1.7495, 35.3)),
    (-40.47, 2.0, (1.7, 48.1)),
    (40.47, 26.32, None),
    (-46.838, 2.0, (1.78472, 25.7)),  # 15
    (-63.487, 3.18, None),
    (91.139, 4.4, (1.54814, 45.8)),
    (-91.139, 67.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5325234A/example-1")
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
