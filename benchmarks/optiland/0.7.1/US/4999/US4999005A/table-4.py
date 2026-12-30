"""Infrared imaging lens for 3 to 12 um in one focus, f/1.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (128.48666, 17.78, 2.4981),  # 1
    (-461.91881, 0.127, None),
    (-450.33311, 7.62, 4.004312),
    (-1196.03825, 0.127, None),
    (-3821.4173, 6.35, 2.406533),  # 5
    (178.48478, 162.62187, None),
    (43.60774, 11.43, 2.4981),
    (1626.01427, 0.127, None),
    (3421.56136, 5.588, 4.004312),
    (267.10564, 0.254, None),  # 10
    (185.03062, 5.588, 2.406533),
    (39.84447, 26.162, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4999005A/table-4")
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
