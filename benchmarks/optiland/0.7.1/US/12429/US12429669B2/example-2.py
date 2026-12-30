"""Wide-angle lens, 9 elements, 3.97 mm, f/3.5. Optiland 0.7.1.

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
    (36.663, 1.5, 1.6779),  # 1
    (10.546, 9.15, None),
    (750.003, 0.98, 1.8515),
    (14.455, 21.97, None),
    (INF, 10.1, 1.60311),  # 5
    (INF, 1.05, None),
    (-135.559, 2.68, 1.6398),
    (-24.31, 2.92, None),
    (24.55, 0.5, 1.8515),
    (6.589, 2.25, 1.69895),  # 10
    (25.425, 2.05, None),
    (INF, 2.55, None),
    (INF, 10.1, 1.60311),
    (INF, 1.0, None),
    (16.458, 4.75, 1.497),  # 15
    (-9.533, 0.8, 1.90043),
    (-13.785, 1.2, None),
    (17.501, 0.8, 1.95375),
    (8.34, 3.37, 1.497),
    (750.003, 19.88, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12429669B2/example-2")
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
