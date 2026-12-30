"""US3994573A, example 2: mirror lens for photographing an X-ray screen. Optiland 0.7.1.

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
    (-840.3, 27.0, 1.62004),  # 1
    (-313.3, 143.1, None),
    (-180.1, 21.0, 1.51633),
    (-341.0, -21.0, "mirror"),
    (-180.1, -143.1, None),  # 5
    (-313.3, -27.0, 1.62004),
    (-840.3, -10.9, None),
    (-90.0, -20.6, 1.51633),
    (-149.2, -2.6, None),
    (-93.6, -12.0, 1.71736),  # 10
    (-56.0, -36.0, 1.51633),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3994573A/example-2")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_corrector"] = None  # this program cannot calculate it
out["f_mangin"] = None  # this program cannot calculate it
out["f_flattener"] = None  # this program cannot calculate it
print(json.dumps(out))
