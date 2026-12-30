"""Wide-angle lens, 9 elements, 4.4 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.25714

ROWS = [  # radius, thickness, index
    (41.519, 1.5, 1.55032),  # 1
    (8.751, 7.75, None),
    (197.472, 1.2, 2.001),
    (13.163, 14.07, None),
    (INF, 9.06, 1.60311),  # 5
    (INF, 1.09, None),
    (-56.756, 1.46, 1.53172),
    (-16.788, 2.0, None),
    (-349.205, 0.5, 1.8515),
    (7.979, 2.37, 1.72151),  # 10
    (-54.383, 2.05, None),
    (INF, 2.55, None),
    (INF, 10.1, 1.60311),
    (INF, 1.11, None),
    (13.766, 5.32, 1.497),  # 15
    (-9.495, 0.8, 1.804),
    (-15.473, 0.89, None),
    (16.235, 0.8, 2.001),
    (7.488, 4.05, 1.497),
    (750.003, 18.34, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12429669B2/example-6")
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
