"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 196.018  # of the object

ROWS = [  # radius, thickness, index
    (-5157.341, 35.0, 1.508385),  # 1
    (-342.424, 264.35, None),
    (418.888, 35.0, 1.508385),
    (-2971.961, 0.1, None),
    (479.951, 35.0, 1.508385),  # 5
    (219.08, 314.8, None),
    (-194.621, 18.0, 1.508385),
    (-370.491, 159.4, None),
    (-586.251, -159.4, "mirror"),
    (-370.491, -18.0, 1.508385),  # 10
    (-194.621, -187.6, None),
    (-275.679, -35.5, 1.508385),
    (507.601, -112.35, None),
    (144.909, -6.5, 1.508385),
    (-700.764, -35.7, None),  # 15
    (198.506, -35.0, 1.508385),
    (137.057, -793.6, None),
    (934.699, 697.1, "mirror"),
    (167.048, 23.8, 1.467877),
    (-305.25, 3.25, None),  # 20
    (-269.515, 6.5, 1.508385),
    (1602.279, 0.1, None),
    (83.085, 35.0, 1.467871),
    (534.963, 8.0, None),
    (-2442.622, 28.5, 1.508385),  # 25
    (51.803, 1.35, None),
    (52.498, 23.6, 1.467877),
    (895.515, 0.1, None),
    (159.859, 23.4, 1.467877),
    (1657.174, 0.1, None),  # 30
    (216.018, 7.5, 1.508385),
    (434.319, 15.0, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5668673A/embodiment-8")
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
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
