"""US20120063011A1/example-1: camera lens, 11 elements, 50.688 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 50.688 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.666, 9.2, (1.83481, 42.7)),  # 1
    (26.888, 6.47, None),
    (85.626, 6.5, (1.84666, 23.9)),
    (26.887, 8.32, None),
    (97.855, 9.89, (1.883, 40.8)),  # 5
    (-45.984, 10.02, (1.48749, 70.2)),
    (33.114, 9.55, (1.83481, 42.7)),
    (73.76, 1.85, None),
    (-47.229, 4.89, (1.62041, 60.3)),
    (-28.844, 6.75, None),  # 10
    (INF, 7.64, None),  # 11: stop
    (33.067, 3.04, (1.84666, 23.9)),
    (47.032, 7.21, None),
    (-175.66, 1.3, (1.8, 29.8)),
    (29.231, 12.75, (1.497, 81.5)),  # 15
    (-19.077, 1.63, (1.70154, 41.2)),
    (-43.882, 0.2, None),
    (-144.9, 4.35, (1.83481, 42.7)),
    (-46.43, 61.835, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US20120063011A1/example-1")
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
