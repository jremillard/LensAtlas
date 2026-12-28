"""US6844991B2/example-1: fisheye lens, 8 elements, 10 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 10 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (70, 1.5, (1.60311, 60.68)),  # 1
    (14.9, 13.6, None),
    (36.5, 1.0, (1.7725, 49.61)),
    (15.3, 16.9, None),
    (-956.3, 1.0, (1.755, 52.32)),  # 5
    (10.25, 3.6, (1.68893, 31.07)),
    (-66.6, 0.85, None),
    (INF, 8.2, None),  # 8: stop
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 3.98, None),  # 10
    (78.5, 2.43, (1.456, 90.3)),
    (-32.6, 1.0, None),
    (-232.9, 1.0, (1.84666, 23.78)),
    (27.2, 4.0, (1.48749, 70.24)),
    (-29.9, 0.1, None),  # 15
    (41.2, 3.78, (1.48749, 70.24)),
    (-45.873, 38.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US6844991B2/example-1")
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
