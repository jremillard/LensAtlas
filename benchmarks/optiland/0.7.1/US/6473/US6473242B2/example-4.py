"""Projection lens for three light valves, 70.2 mm, F/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius, thickness, index
    (79.052, 4.44, 1.80401),  # 1
    (428.175, 17.2, None),
    (41.253, 2.9, 1.75844),
    (20.235, 35.16, None),
    (-42.061, 23.1, 1.59446),  # 5
    (-34.892, 11.17, None),
    (-304.558, 3.95, 1.76167),
    (115.937, 2.97, None),
    (908.371, 6.92, 1.59446),
    (-82.687, 0.8, None),  # 10
    (90.233, 9.88, 1.59446),
    (-168.25, 1.0, None),
    (INF, 102.5, 1.51872),
    (INF, 3.0, 1.51045),
    (INF, 20.07532, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6473242B2/example-4")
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
out["bf_air"] = focus(lens)
print(json.dumps(out))
