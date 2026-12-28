"""US2736234A/table-1: camera lens, 3 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.37, 6.42, (1.607, 59.5)),  # 1
    (INF, 6.11, None),
    (INF, 7.0, None),  # 3: stop
    (-75.08, 19.11, (1.648, 33.8)),
    (36.18, 5.19, None),  # 5
    (54.61, 5.46, (1.615, 55.5)),
    (-60.24, 70.09, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2736234A/table-1")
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
