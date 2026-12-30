"""Telephoto lens, 22 elements, 780 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 97.5

ROWS = [  # radius, thickness, index
    (195.329, 8.988, 1.433837),  # 1
    (-26364.519, 0.5, None),
    (109.812, 9.691, 1.433837),
    (284.676, 60.82, None),
    (114.988, 2.7, 1.883),  # 5
    (58.226, 9.887, 1.437001),
    (257.69, 1.0, None),
    (82.822, 10.837, 1.437001),
    (-150.828, 2.5, 1.48749),
    (114.026, 9.268, None),  # 10
    (69.04, 1.8, 1.883),
    (52.239, 4.278, 1.66382),
    (68.88, 36.122, None),
    (INF, 14.926, None),
    (-6404.001, 1.4, 1.48749),  # 15
    (60.905, 24.011, None),
    (-62.158, 3.0, 1.48749),
    (-50.943, 1.5, None),
    (-348.24, 3.5, 1.61266),
    (-40.905, 1.2, 1.59319),  # 20
    (107.146, 2.7, None),
    (-282.696, 1.2, 1.59349),
    (118.438, 2.0, None),
    (34.139, 6.3, 1.58144),
    (-31.938, 1.4, 1.59319),  # 25
    (86.99, 3.741, None),
    (-81.495, 1.4, 1.92286),
    (36.499, 6.0, 1.62004),
    (-51.643, 4.422, None),
    (70.463, 7.0, 1.66446),  # 30
    (-28.039, 1.4, 1.59319),
    (-52.198, 2.0, None),
    (-52.381, 1.4, 1.883),
    (27.748, 9.0, 1.737999),
    (-26.889, 1.4, 1.883),  # 35
    (-195.546, 92.184552, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12372741B2/table-10")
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
lens = build(ROWS, angle=1.565)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
