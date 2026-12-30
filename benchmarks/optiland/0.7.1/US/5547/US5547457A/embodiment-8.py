"""Endoscope objective, 6 elements, 1.019 mm, f/4.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.051  # no value depends on it
DISTANCE = 9.4307  # of the object

ROWS = [  # radius, thickness, index
    (INF, 0.4205, 1.84738),  # 1
    (0.9715, 0.5698, None),
    (1.431, 0.8199, 1.84738),
    (INF, 0.5359, None),
    (INF, 0.0, None),  # 5
    (6.1696, 0.5205, 1.5163),
    (INF, 0.3108, None),
    (INF, 0.4707, 1.84738),
    (-4.7539, 0.1973, None),
    (1.7755, 0.8298, 1.61222),  # 10
    (-0.8794, 0.3176, 1.84738),
    (-1.6511, 0.3899, None),
    (INF, 0.6431, 1.5163),
    (INF, 0.057, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5547457A/embodiment-8")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
