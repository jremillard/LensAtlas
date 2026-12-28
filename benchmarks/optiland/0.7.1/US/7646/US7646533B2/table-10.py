"""US7646533B2/table-10: catadioptric microscope objective, 12 elements, 4.0008 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.213  # um
STOP = 1  # not given here
EPD = 7.7616

ROWS = [  # radius, thickness, index
    (22.471, 1.25, 1.53518),  # 1
    (7.395, 2.0, None),
    (39.732, 2.0, 1.53518),
    (-52.562, 0.1, None),
    (17.947, 2.25, 1.53518),  # 5
    (8869.5, 0.1, None),
    (6.686, 1.5, 1.53518),
    (5.427, 4.362, None),
    (-9.58, 2.001, 1.53518),
    (-7.651, 4.474, None),  # 10
    (-23.309, 2.0, 1.53518),
    (-10.088, 0.566, None),
    (-18.544, 2.0, 1.53518),
    (-10.746, 0.1, None),
    (-14.286, 2.0, 1.53518),  # 15
    (-9.423, 0.1, None),
    (7.162, 2.5, 1.53518),
    (261.022, 1.999, None),
    (INF, 9.522, None),
    (-141.985, 2.253, 1.53518),  # 20
    (-141.433, 1.364, None),
    (106.906, 3.872, 1.53518),
    (INF, -3.872, "mirror"),
    (106.906, -1.364, None),
    (-141.433, -2.253, 1.53518),  # 25
    (-141.985, -9.522, None),
    (19.985, 9.522, "mirror"),
    (-141.985, 2.253, 1.53518),
    (-141.433, 1.364, None),
    (106.906, 3.872, 1.53518),  # 30
    (INF, 0.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-10")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        if index == "mirror":
            material = "mirror"
        else:
            material = IdealMaterial(index) if index else "air"
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=material,
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(paraxial_focus(lens))
print(json.dumps(out))
