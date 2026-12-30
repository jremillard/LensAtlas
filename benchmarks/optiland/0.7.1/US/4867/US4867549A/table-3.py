"""Re-imaging system between a photo lens and a television camera. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it
DISTANCE = -3.58  # of the object

ROWS = [  # radius, thickness, index
    (1555.419, 5.5, 1.90265),  # 1
    (-103.087, 1.0, None),
    (41.84, 8.5, 1.90265),
    (432.93, 25.5, None),
    (93.787, 6.0, 1.86074),  # 5
    (-51.472, 1.5, None),
    (-30.505, 1.5, 1.5168),
    (13.863, 10.0, None),
    (-14.181, 1.5, 1.72825),
    (93.203, 7.0, 1.79668),  # 10
    (-18.807, 1.5, None),
    (INF, 79.0, 1.90265),
    (INF, 31.1, None),
    (169.708, 2.5, 1.61266),
    (108.088, 5.0, 1.49782),  # 15
    (-46.362, 0.7, None),
    (53.378, 5.0, 1.59319),
    (-44.517, 2.0, 1.84042),
    (-272.067, 13.64, None),
    (INF, 1.5, 1.5444),  # 20
    (INF, 7.0, 1.5168),
    (INF, 50.5, 1.6968),
    (INF, 10.0, 1.5168),
    (INF, 10.23, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4867549A/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
