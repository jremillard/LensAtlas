"""US8773783B2/example-2: camera lens, 10 elements, 83.3 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 83.3 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (102.902, 2.53, (1.84666, 23.8)),  # 1
    (163.192, 0.15, None),
    (43.649, 5.86, (1.5924, 68.3)),
    (122.954, 1.73, None),
    (40.248, 9.19, (1.72916, 54.7)),  # 5
    (94.917, 1.3, (1.69591, 17.7)),
    (262.229, 2.7, (1.80518, 25.4)),
    (25.845, 8.06, None),
    (INF, 20.75, None),  # 9: stop
    (-28.746, 2.4, (1.72825, 28.5)),  # 10
    (-137.398, 1.08, None),
    (-63.671, 8.56, (1.883, 40.8)),
    (-36.024, 0.15, None),
    (96.577, 4.6, (1.7725, 49.6)),
    (-115.161, 1.5, None),  # 15
    (-135.342, 1.9, (1.62588, 35.7)),
    (70.73, 4.54, (1.883, 40.8)),
    (-389.95, 39.11, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US8773783B2/example-2")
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
