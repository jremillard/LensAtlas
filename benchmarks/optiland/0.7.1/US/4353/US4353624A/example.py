"""US4353624A/example: relay lens, 6 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here
EPD = 1.0

ROWS = [  # radius, thickness, index
    (-31.329, 1.5, 1.6425),  # 1
    (16.617, 3.0, 1.497),
    (240.41, 10.0, None),
    (695.54, 2.0, 1.56138),
    (48.835, 6.0, 1.48749),  # 5
    (-27.401, 0.5, None),
    (25.499, 6.5, 1.5119),
    (-53.219, 10.5, None),
    (-24.213, 2.5, 1.56013),
    (33.222, 10.0, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US4353624A/example")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def beam_ratio(lens):
    """Height of the entering marginal ray divided by that at the last surface."""
    y, _ = lens.paraxial.marginal_ray()
    return abs(value(y[1]) / value(y[-2]))


lens = build(ROWS, EPD)
out = {}
out["m"] = 1 / beam_ratio(lens)
out["fg1"] = value(build(ROWS[0:3], 1.0).paraxial.f2())
out["fg2"] = value(build(ROWS[3:8], 1.0).paraxial.f2())
out["fg3"] = value(build(ROWS[8:10], 1.0).paraxial.f2())
print(json.dumps(out))
