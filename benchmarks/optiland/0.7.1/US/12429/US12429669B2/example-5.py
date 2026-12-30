"""Wide-angle lens, 10 elements, 3.97 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.13429

ROWS = [  # radius, thickness, index
    (28.676, 1.5, 2.001),  # 1
    (7.352, 5.23, None),
    (750.013, 0.98, 2.00069),
    (15.922, 1.7, None),
    (INF, 9.9, 1.60311),  # 5
    (INF, 2.61, None),
    (-37.532, 1.54, 1.51823),
    (-11.282, 2.0, None),
    (-16.12, 0.5, 1.91082),
    (6.48, 2.28, 1.80809),  # 10
    (-20.068, 2.05, None),
    (INF, 4.01, None),
    (INF, 8.32, 1.60311),
    (INF, 1.0, None),
    (12.083, 4.04, 1.51633),  # 15
    (-20.607, 1.16, None),
    (36.247, 4.18, 1.497),
    (-8.255, 0.8, 2.001),
    (-22.198, 0.5, None),
    (16.406, 0.8, 1.95375),  # 20
    (7.2, 4.1, 1.497),
    (750.105, 15.62, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12429669B2/example-5")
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
lens = build(ROWS, angle=72.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
