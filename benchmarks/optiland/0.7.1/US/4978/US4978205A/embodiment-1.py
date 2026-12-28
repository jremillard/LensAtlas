"""US4978205A/embodiment-1: telephoto lens, 11 elements, 297 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 297 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (109.927, 15.6, (1.49782, 82.6)),  # 1
    (13476.664, 0.3, None),
    (114.12, 16.5, (1.49782, 82.6)),
    (-473.43, 3.7, None),
    (-370.5, 4.5, (1.7495, 35.2)),  # 5
    (307.534, 35.98, None),
    (83.463, 2.3, (1.713, 53.9)),
    (37.445, 12.9, (1.5186, 69.9)),
    (179.291, 3.01, None),
    (221.841, 7.6, (1.80384, 33.9)),  # 10
    (-81.907, 1.9, (1.60311, 60.7)),
    (89.196, 4.0, None),
    (INF, 1.4, None),  # 13: stop
    (-140, 1.9, (1.7481, 52.3)),
    (70.483, 14.84, None),  # 15
    (135.437, 6.9, (1.49782, 82.6)),
    (-72.013, 1.6, None),
    (-51.654, 6.5, (1.79504, 28.6)),
    (-207.775, 5.5, None),
    (-336.248, 5.6, (1.75692, 31.6)),  # 20
    (-66.78, 38.35, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 78.5, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4978205A/embodiment-1")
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
