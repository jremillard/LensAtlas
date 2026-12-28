"""US3936153A/table-1: camera lens, 5 elements, 1 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.3437, 0.0441, (1.5714, 53)),  # 1
    (0.4709, 0.3538, None),
    (0.6206, 0.28, (1.6583, 58.5)),
    (-1.8643, 0.1661, None),
    (INF, 0.1521, None),  # 5: stop
    (-0.4012, 0.0379, (1.6889, 31.2)),
    (2.393, 0.0283, None),
    (-1.4595, 0.067, (1.72, 50.3)),
    (-0.4496, 0.0029, None),
    (2.4019, 0.068, (1.6204, 60.3)),  # 10
    (-1.1931, 1.06, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3936153A/table-1")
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
