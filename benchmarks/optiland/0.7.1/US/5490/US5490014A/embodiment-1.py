"""US5490014A/embodiment-1: camera lens, 12 elements, 195 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 195 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (148.75, 11.5, (1.49782, 82.6)),  # 1
    (-1205.785, 0.3, None),
    (142.017, 14.5, (1.49782, 82.6)),
    (-320.577, 2.0, None),
    (-307.636, 3.7, (1.7495, 35.2)),  # 5
    (280.469, 1.0, None),
    (136.923, 8.0, (1.49782, 82.6)),
    (348.636, 30.9, None),
    (121.116, 3.9, (1.64, 60)),
    (41.001, 15.0, (1.59319, 67.9)),  # 10
    (178.431, 5.9982, None),
    (-1353.905, 6.0, (1.84666, 23.8)),
    (-105.258, 3.0, (1.5168, 64.1)),
    (76.392, 7.1, None),
    (-104.451, 3.5, (1.4645, 65.7)),  # 15
    (61.871, 22.7762, None),
    (1692.861, 7.5, (1.6935, 53.7)),  # 17: stop
    (-47.031, 2.5, (1.74, 28.2)),
    (-306.591, 0.3, None),
    (129.809, 6.0, (1.77279, 49.4)),  # 20
    (-165.858, 78.9864, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US5490014A/embodiment-1")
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
