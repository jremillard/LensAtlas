"""US7646533B2/table-4: catadioptric microscope objective, 9 elements, 4.6536 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1
EPD = 9.0281

ROWS = [  # radius, thickness, index
    (INF, 5.623, None),  # 1: stop
    (-246.131, 3.5, 1.499683),
    (-7.989, 0.1, None),
    (27.207, 2.0, 1.499683),
    (-30.185, 2.38, None),  # 5
    (-8.354, 5.185, 1.499683),
    (-9.929, 10.991, None),
    (-40.672, 25.0, 1.499683),
    (-34.03, 7.923, None),
    (-1215.7, -7.923, "mirror"),  # 10
    (-34.03, -25.0, 1.499683),
    (-40.672, -10.991, None),
    (44.837, 10.991, "mirror"),
    (-40.672, 25.0, 1.499683),
    (-34.03, 7.923, None),  # 15
    (INF, 0.8, None),
    (8.049, 2.0, 1.499683),
    (-11.644, 1.2, None),
    (INF, 14.717, None),
    (-818.577, 3.658, 1.499683),  # 20
    (-698.747, -3.658, "mirror"),
    (-818.577, -14.717, None),
    (23.366, 14.717, "mirror"),
    (-818.577, 3.658, 1.499683),
    (-698.747, 0.3, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-4")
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
