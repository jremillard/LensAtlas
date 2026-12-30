"""Wide-angle lens, 10 elements, 2.95 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.7375

ROWS = [  # radius, thickness, index
    (37.852, 1.5, 1.6779),  # 1
    (10.15, 7.75, None),
    (94.571, 0.98, 1.95375),
    (13.924, 23.23, None),
    (INF, 9.58, 2.00069),  # 5
    (INF, 5.31, None),
    (-749.999, 1.4, 1.56732),
    (-29.597, 2.0, None),
    (19.516, 0.5, 1.8515),
    (4.83, 1.62, 1.7552),  # 10
    (11.726, 0.87, None),
    (-12.07, 1.38, 1.62004),
    (-9.839, 2.0, None),
    (INF, 2.45, None),
    (INF, 6.04, 2.00069),  # 15
    (INF, 3.81, None),
    (13.248, 4.86, 1.497),
    (-8.191, 0.8, 1.90043),
    (-12.068, 3.16, None),
    (17.035, 0.8, 1.91082),  # 20
    (6.351, 3.7, 1.55032),
    (750.014, 15.86, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12429669B2/example-4")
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
