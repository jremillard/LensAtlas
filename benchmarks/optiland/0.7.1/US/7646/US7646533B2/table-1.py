"""US7646533B2/table-1: catadioptric microscope objective, 12 elements, 4.0002 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 1  # not given here
EPD = 7.7604

ROWS = [  # radius, thickness, index
    (25.245, 1.25, 1.499683),  # 1
    (7.348, 2.0, None),
    (40.258, 2.0, 1.499683),
    (-42.215, 0.1, None),
    (19.413, 2.25, 1.499683),  # 5
    (-655.879, 0.1, None),
    (6.345, 1.499, 1.499683),
    (5.264, 4.413, None),
    (-8.33, 2.241, 1.499683),
    (-7.445, 2.0, None),  # 10
    (107.69, 6.435, 1.499683),
    (-14.353, 0.5, None),
    (-19.543, 2.0, 1.499683),
    (-11.311, 0.1, None),
    (-21.046, 2.0, 1.499683),  # 15
    (-10.797, 0.1, None),
    (7.342, 2.5, 1.499683),
    (-154.636, 1.999, None),
    (INF, 9.271, None),
    (-132.032, 2.25, 1.499683),  # 20
    (-135.713, 1.053, None),
    (91.236, 3.466, 1.499683),
    (INF, -3.466, "mirror"),
    (91.236, -1.053, None),
    (-135.713, -2.25, 1.499683),  # 25
    (-132.032, -9.271, None),
    (19.013, 9.271, "mirror"),
    (-132.032, 2.25, 1.499683),
    (-135.713, 1.053, None),
    (91.236, 3.466, 1.499683),  # 30
    (INF, 0.3, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-1")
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
