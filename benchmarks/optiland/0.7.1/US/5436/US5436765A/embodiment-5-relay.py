"""Relay lens for a head-mounted display, 8 elements, 14.619 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.73  # no value depends on it

ROWS = [  # radius, thickness, index
    (80.99141, 1.0, 1.7552),  # 1
    (24.92726, 36.58627, None),
    (70.69727, 1.0, 1.48749),
    (13.98134, 1.715769, None),
    (25.50551, 1.0, 1.6727),  # 5
    (16.5204, 10.406194, 1.744),
    (-33.01851, 7.389077, None),
    (403.63217, 1.0, 1.7552),
    (20.12047, 9.088408, 1.48749),
    (-17.91058, 16.623492, None),  # 10
    (33.65736, 16.0, 1.55232),
    (-26.63178, 1.0, 1.7552),
    (INF, -0.8094738, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0):
    lens = Optic("US5436765A/embodiment-5-relay")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["F_2"] = focal_length(build(ROWS[0:2]))
out["F_1"] = None  # this program cannot calculate it
print(json.dumps(out))
