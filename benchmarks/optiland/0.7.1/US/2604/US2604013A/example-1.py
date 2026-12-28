"""US2604013A/example-1: camera lens, 7 elements, 100 mm, f/0.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 100 / 0.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (144.45, 15.12, (1.611, 58.8)),  # 1
    (533.5, 8.78, None),
    (106.34, 16.48, (1.611, 58.8)),
    (263.3, 30.32, None),
    (-177.84, 7.56, (1.72, 29.3)),  # 5
    (62.83, 20.16, (1.734, 51.2)),  # 6: stop
    (193.16, 3.65, None),
    (103.06, 15.75, (1.611, 58.8)),
    (-873.8, 32.07, None),
    (42.61, 15.22, (1.697, 56.2)),  # 10
    (177, 21.07, None),
    (-46.97, 3.54, (1.523, 58.6)),
    (INF, 6.6, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2604013A/example-1")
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
