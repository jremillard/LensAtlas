"""US3737214A/example-1: fisheye lens, 12 elements, 6.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 6.3 / 2.8

ROWS = [  # radius, thickness, index
    (143.47, 7.0, 1.5168),  # 1
    (52.5, 28.0, None),
    (76.4, 3.8, 1.5168),
    (31.521, 21.8, None),
    (150, 3.0, 1.5168),  # 5
    (17.1, 16.5, None),
    (-60, 7.0, 1.62041),
    (22.625, 0.6, None),
    (23.9, 12.6, 1.72825),
    (78.988, 25.0, None),  # 10
    (INF, 1.8, 1.51823),
    (INF, 2.8, None),
    (278.333, 3.0, 1.64831),
    (-185.42, 0.1, None),
    (52.03, 7.0, 1.53375),  # 15
    (-28.5, 2.0, 1.7725),
    (-77, 4.6, None),
    (INF, 8.4, None),  # 18: stop
    (45, 8.0, 1.51823),
    (-14.4, 0.6, 1.79631),  # 20
    (-34.5, 0.1, None),
    (-110, 1.0, 1.71736),
    (35, 3.5, 1.5168),
    (-25.763, 37.657, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3737214A/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(glass) if glass else "air",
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
