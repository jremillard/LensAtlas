"""US4468097A/embodiment-2: camera lens, 15 elements, 80 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 80 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (164, 2.7, (1.7552, 27.6)),  # 1
    (105.11, 10.5, (1.50032, 82.3)),
    (-425.427, 0.2, None),
    (160, 5.0, (1.50032, 82.3)),
    (405.897, 4.2245, None),  # 5
    (-300, 1.6, (1.78797, 47.5)),
    (80.9, 9.0, (1.7552, 27.6)),
    (-66.99, 1.45, (1.58144, 40.8)),
    (90, 6.6, None),
    (-80, 1.8, (1.58913, 61.2)),  # 10
    (346.871, 50.425, None),
    (200, 7.0, (1.67025, 57.6)),
    (-65, 1.45, (1.80518, 25.4)),
    (-149.342, 22.928, None),
    (INF, 2.39, None),  # 15: stop
    (41.2, 6.0, (1.78797, 47.5)),
    (158.55, 6.0, None),
    (-206.77, 4.5, (1.78797, 47.5)),
    (-80.9, 1.5, None),
    (-78.547, 2.0, (1.7552, 27.6)),  # 20
    (147.06, 19.0, None),
    (260, 3.5, (1.63854, 55.5)),
    (-299.3, 22.7, None),
    (-24.38, 3.0, (1.713, 54)),
    (-48.971, 0.2, None),  # 25
    (77, 4.5, (1.61293, 37)),
    (-295.287, 40.639, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4468097A/embodiment-2")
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
