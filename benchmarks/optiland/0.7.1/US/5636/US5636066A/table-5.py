"""Lithography lens for 193 nm with three concave mirrors, same size, NA 0.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 12  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 15.5  # of the object

ROWS = [  # radius, thickness, index
    (125.97, 18.5, 1.561),  # 1
    (138.88, 1.0, None),
    (425.68, 19.0, 1.561),
    (-190.98, 7.0, None),
    (-69.1, 7.0, 1.561),  # 5
    (-55.19, 0.1, None),
    (310.82, 31.0, 1.561),
    (327.82, 1188.0, None),
    (-1189.91, -1148.7, "mirror"),
    (206.41, -53.0, 1.561),  # 10
    (137.56, -191.0, None),
    (277.08, 191.0, "mirror"),
    (137.56, 53.0, 1.561),
    (206.41, 1148.7, None),
    (-1189.91, -1188.0, "mirror"),  # 15
    (327.82, -31.0, 1.561),
    (310.82, -0.1, None),
    (-55.19, -7.0, 1.561),
    (-69.1, -7.0, None),
    (-190.98, -19.0, 1.561),  # 20
    (425.68, -1.0, None),
    (138.88, -18.5, 1.561),
    (125.97, -15.4, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5636066A/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
