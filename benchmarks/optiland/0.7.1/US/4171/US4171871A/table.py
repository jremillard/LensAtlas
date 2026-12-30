"""Wynne-Dyson 1:1 lens for chip making, NA 0.30. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 0.39  # of the object

ROWS = [  # radius, thickness, index
    (INF, 20.0, 1.55663),  # 1
    (INF, 5.0, 1.52241),
    (-20.41, 4.3, 1.60328),
    (-37.74, 6.8, 1.58304),
    (-37.88, 70.2, None),  # 5
    (-108.57, 8.0, 1.55663),
    (-125.73, 10.4, 1.61989),
    (-125.05, -10.4, "mirror"),
    (-125.73, -8.0, 1.55663),
    (-108.57, -70.2, None),  # 10
    (-37.88, -6.8, 1.58304),
    (-37.74, -4.3, 1.60328),
    (-20.41, -5.0, 1.52241),
    (INF, -20.0, 1.55663),
    (INF, -0.39, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4171871A/table")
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
