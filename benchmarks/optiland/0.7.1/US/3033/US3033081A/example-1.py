"""US3033081A/example-1: telephoto lens, 6 elements, 1 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.61183, 0.07492, (1.62041, 60.3)),  # 1
    (7.46413, 0.00085, None),
    (0.34634, 0.05623, (1.62041, 60.3)),
    (0.65803, 0.04023, None),
    (0.70437, 0.14808, (1.51009, 63.4)),  # 5
    (-2.51018, 0.01339, (1.72825, 28.3)),
    (0.22914, 0.1112, None),
    (INF, 0.11003, None),  # 8: stop
    (0.72151, 0.02677, (1.7234, 38)),
    (0.29815, 0.08923, (1.72825, 28.3)),  # 10
    (4.53777, 0.31813, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3033081A/example-1")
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
