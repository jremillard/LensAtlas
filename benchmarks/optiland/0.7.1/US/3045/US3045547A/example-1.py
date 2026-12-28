"""US3045547A/example-1: camera lens, 9 elements, 1 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 1 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-12.34, 0.258, (1.744, 44.9)),  # 1
    (1.927, 1.098, (1.5145, 54.6)),
    (-3.304, 0.037, None),
    (5.97, 0.489, (1.74, 28.2)),
    (-4.617, 0.208, (1.5111, 60.5)),  # 5
    (0.92, 3.213, None),  # 6: stop
    (100.5, 0.146, (1.6727, 32.2)),
    (3.388, 0.553, (1.5687, 63.1)),
    (-2.411, 0.005, None),
    (4.044, 0.393, (1.6779, 55.5)),  # 10
    (-8.571, 0.005, None),
    (2.763, 0.53, (1.6031, 60.7)),
    (-1.998, 0.115, (1.6989, 30.1)),
    (6.61, 1.9, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3045547A/example-1")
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
