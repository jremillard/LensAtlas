"""Block of plastic with lenses made of air, 0.73 mm, f/1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.036  # no value depends on it

ROWS = [  # radius, thickness, index
    (2.094874, 0.125, 1.491),  # 1
    (-10.990797, 0.06, None),
    (1.390682, 0.5, 1.491),
    (1.82348, 0.06, None),
    (0.707941, 0.5, 1.491),  # 5
    (0.68275, 0.06, None),
    (0.25, 0.417673, 1.491),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3976364A/fig-4a")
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
out["lsa_0.1"] = None  # this program cannot calculate it
out["lsa_0.2"] = None  # this program cannot calculate it
out["lsa_0.3"] = None  # this program cannot calculate it
out["lsa_0.4"] = None  # this program cannot calculate it
print(json.dumps(out))
