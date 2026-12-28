"""US2959100A/example-1: camera lens, 6 elements, 100 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8  # the stop is behind it, no result depends on that
EPD = 100 / 3.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (193, 4.2, (1.6228, 56.9)),  # 1
    (62.434, 58.0, None),
    (-350, 10.0, (1.62536, 35.6)),
    (-227, 38.5, None),
    (122, 8.5, (1.61272, 58.6)),  # 5
    (-143.716, 0.5, None),
    (58.8, 6.0, (1.62536, 35.6)),
    (105.562, 16.0, None),  # 8: stop
    (-100, 6.6, (1.7552, 27.5)),
    (65.5, 8.0, None),  # 10
    (INF, 10.0, (1.6172, 54)),
    (-52.344, 125.842, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US2959100A/example-1")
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
