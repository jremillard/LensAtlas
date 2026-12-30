"""Telephoto lens, 11 elements, 392.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (166.107, 23.45, 1.55994),  # 1
    (-588.577, 32.55, None),
    (-342.012, 6.38, 1.79015),
    (170.218, 1.9, None),
    (152.613, 15.45, 1.48747),  # 5
    (-6433.0, 12.85, None),
    (148.127, 12.5, 1.55994),
    (467.06, 86.0, None),
    (-203.267, 5.04, 1.8108),
    (160.078, 8.0, 1.72311),  # 10
    (-458.164, 34.53, None),
    (73.518, 12.75, 1.55413),
    (-73.518, 4.0, 1.6903),
    (-831.4, 5.0, None),
    (201.034, 4.0, 1.61669),  # 15
    (70.365, 10.4, None),
    (-154.315, 5.8, 1.7918),
    (-72.386, 7.2, None),
    (INF, 9.55, None),
    (-49.563, 4.0, 1.65391),  # 20
    (-181.867, 69.29, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5388006A/lens-2a")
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
out["bf"] = focus(lens)
print(json.dumps(out))
