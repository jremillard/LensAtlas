"""US5402268A/embodiment-1: telephoto lens, 13 elements, 200 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 200 / 4

ROWS = [  # radius, thickness, (index, Abbe number)
    (197.971, 2.5, (1.80384, 33.9)),  # 1
    (85.604, 7.0, (1.49782, 82.6)),
    (-206.085, 0.3, None),
    (71.626, 6.0, (1.49782, 82.6)),
    (432.817, 6.64, None),  # 5
    (79.137, 2.5, (1.79631, 40.9)),
    (39.959, 8.8, (1.60311, 60.7)),
    (484.258, 5.14, None),
    (196.475, 2.0, (1.6228, 57)),
    (31.414, 5.0, (1.80384, 33.9)),  # 10
    (62.33, 3.7, None),
    (-105.523, 4.0, (1.80518, 25.4)),
    (-59.02, 2.0, (1.62041, 60.1)),
    (49.151, 45.12, None),
    (INF, 0.0, None),  # 15: stop
    (1213.454, 2.0, (1.68893, 31.1)),
    (69.615, 6.0, (1.62041, 60.1)),
    (-59.143, 46.5, None),
    (-72.715, 2.5, (1.77279, 49.4)),
    (-436.246, 0.4, None),  # 20
    (86.92, 6.0, (1.54814, 45.9)),
    (815.561, 58.9638, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5402268A/embodiment-1")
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
