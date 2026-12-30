"""Oil immersion objective for polarizing microscopes, NA 1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

ROWS = [  # radius, thickness, index
    (-13.06, 1.56, 1.50378),  # 1
    (14.52, 0.01, 1.56444),
    (14.52, 4.82, 1.58144),
    (-18.69, 11.2, None),
    (17.07, 1.6, 1.6779),  # 5
    (7.78, 0.01, 1.56444),
    (7.78, 6.06, 1.43389),
    (-15.82, 0.01, 1.56444),
    (-15.82, 1.49, 1.59551),
    (111.95, 0.84, None),  # 10
    (9.4, 6.7, 1.497),
    (-9.39, 0.01, 1.56444),
    (-9.39, 1.09, 1.58144),
    (7.84, 0.01, 1.56444),
    (7.84, 4.1, 1.43875),  # 15
    (-118.41, 0.27, None),
    (5.32, 3.01, 1.497),
    (32.9, 0.1, None),
    (2.38, 2.78, 1.7865),
    (1.44, 0.01, 1.56444),  # 20
    (1.44, 0.3, 1.50378),
    (INF, 0.13, 1.515),
    (INF, 0.17, 1.521),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6137626A/table-8")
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


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
