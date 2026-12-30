"""Stepper lens for deep ultraviolet light with one mirror, NA 0.35, 1 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2498  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 1.518  # of the object

ROWS = [  # radius, thickness, index
    (INF, 36.75, 1.467369),  # 1
    (INF, 13.72, 1.418866),
    (-56.047, 74.524, 1.507555),
    (-124.368, 380.874, None),
    (-508.0, -380.874, "mirror"),  # 5
    (-124.368, -74.524, 1.507555),
    (-56.047, -13.72, 1.418866),
    (INF, -36.75, 1.467369),
    (INF, -1.518, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5031977A/table-a")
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
out["magnification"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
