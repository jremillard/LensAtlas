"""US3844640A/example-1: camera lens, 8 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.7781, 0.1941, (1.7234, 37.9)),  # 1
    (1.9389, 0.004, None),
    (1.0004, 0.0639, (1.5163, 64)),
    (0.3198, 0.3317, None),
    (81.3104, 0.0833, (1.8052, 25.4)),  # 5
    (0.7185, 0.0157, None),
    (0.7053, 0.1441, (1.8061, 40.8)),
    (-1.3701, 0.0285, (1.699, 30.1)),
    (-1.9958, 0.04784, None),
    (INF, 0.08686, None),  # 10: stop
    (-0.8004, 0.1247, (1.7174, 29.5)),
    (4.5543, 0.04, None),
    (-1.74, 0.111, (1.7292, 54.6)),
    (-0.5547, 0.0029, None),
    (2.6372, 0.0833, (1.6968, 55.6)),  # 15
    (-1.601, 1.1338, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3844640A/example-1")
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
