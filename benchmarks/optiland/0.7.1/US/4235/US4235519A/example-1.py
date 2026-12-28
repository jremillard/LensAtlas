"""US4235519A/example-1: camera lens, 10 elements, 100 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (80.127, 5.07, (1.60729, 59.4)),  # 1
    (45.992, 12.54, None),
    (97.715, 10.21, (1.72, 50.2)),
    (369.75, 7.62, None),
    (-856.45, 3.38, (1.54869, 45.6)),  # 5
    (71.127, 17.65, None),
    (132.11, 7.72, (1.7725, 49.6)),
    (9675.6, 0.56, None),
    (219.29, 16.88, (1.8061, 40.9)),  # 9: stop
    (-56.941, 4.44, (1.59551, 39.2)),  # 10
    (-608.61, 19.38, None),
    (-88.811, 7.8, (1.72825, 28.5)),
    (151.61, 4.2, None),
    (-236.92, 2.82, (1.80518, 25.4)),
    (524.56, 10.42, (1.7725, 49.6)),  # 15
    (-72.31, 0.56, None),
    (1536.1, 7.76, (1.7725, 49.6)),
    (-130.13, 102.74, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4235519A/example-1")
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
