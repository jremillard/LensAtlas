"""US2336300A/example-1: camera lens, 6 elements, 100 mm, f/2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 100 / 2.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (39, 6.5, (1.62, 60.4)),  # 1
    (201.8, 0.2, None),
    (103.6, 2.0, (1.617, 38.5)),
    (27, 7.5, (1.744, 45.7)),
    (194.6, 2.0, None),  # 5
    (-132.2, 1.9, (1.605, 43.6)),
    (28.9, 5.7, None),
    (INF, 5.0, None),  # 8: stop
    (1290, 2.0, (1.523, 50.9)),
    (38.5, 8.0, (1.62, 60.4)),  # 10
    (-62.2, 73.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2336300A/example-1")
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
