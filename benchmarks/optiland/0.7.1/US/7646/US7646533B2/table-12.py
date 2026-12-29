"""US7646533B2/table-12: catadioptric microscope objective, 12 elements, 7.9999 mm, NA 0.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.266  # um
STOP = 13
EPD = 15.52

ROWS = [  # radius, thickness, index
    (95.881, 3.0, 1.499683),  # 1
    (-222.514, 0.25, None),
    (35.188, 1.5, 1.499683),
    (13.819, 3.0, None),
    (38.675, 3.0, 1.499683),  # 5
    (514.805, 4.321, None),
    (20.381, 3.0, 1.499683),
    (46.874, 0.25, None),
    (9.745, 2.5, 1.499683),
    (7.867, 6.168, None),  # 10
    (8.053, 2.5, 1.499683),
    (7.732, 3.863, None),
    (INF, 1.28, None),  # 13: stop
    (-578.786, 3.0, 1.499683),
    (-14.4, 0.25, None),  # 15
    (51.78, 11.257, 1.499683),
    (-14.562, 0.25, None),
    (10.115, 2.0, 1.499683),
    (-26.769, 3.0, None),
    (INF, 8.25, None),  # 20
    (-123.061, 2.5, 1.499683),
    (-137.847, 1.065, None),
    (71.249, 3.447, 1.499683),
    (INF, -3.447, "mirror"),
    (71.249, -1.065, None),  # 25
    (-137.847, -2.5, 1.499683),
    (-123.061, -8.25, None),
    (18.535, 8.25, "mirror"),
    (-123.061, 2.5, 1.499683),
    (-137.847, 1.065, None),  # 30
    (71.249, 3.447, 1.499683),
    (INF, 0.35, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7646533B2/table-12")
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
