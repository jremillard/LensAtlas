"""US3997247A/example-11: camera lens, 8 elements, 1 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 1 / 5.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.76434, 0.128618, (1.64769, 33.86)),  # 1
    (0.73737, 0.257982, None),
    (2.52384, 0.04478, (1.51454, 54.68)),
    (0.59413, 0.77295, None),
    (0.7268, 0.446554, (1.71736, 29.52)),  # 5
    (0.28117, 0.114189, (1.713, 53.85)),
    (-1.45017, 0.05063, None),
    (INF, 0.024998, None),  # 8: stop
    (-0.8333, 0.039307, (1.54883, 45.43)),
    (0.27124, 0.183846, (1.61772, 49.78)),  # 10
    (-0.23152, 0.246538, (1.713, 53.85)),
    (-0.70115, 0.297288, None),
    (-0.36167, 0.137325, (1.4645, 65.7)),
    (-0.85768, 0.35027, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3997247A/example-11")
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
