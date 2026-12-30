"""Telephoto lens, 20 elements, 779.95 mm, f/8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 97.4938

ROWS = [  # radius, thickness, index
    (136.085, 11.698, 1.433837),  # 1
    (2886.82, 93.585, None),
    (84.536, 3.0, 1.90043),
    (57.13, 11.614, 1.437001),
    (342.893, 1.0, None),  # 5
    (77.48, 12.561, 1.496997),
    (-125.841, 2.8, 1.58913),
    (56.63, 2.0, None),
    (49.759, 4.345, 1.66382),
    (60.512, 51.451, None),  # 10
    (INF, 13.975, None),
    (-1013.842, 1.4, 1.48749),
    (88.13, 30.918, None),
    (-77.126, 3.0, 1.48749),
    (-53.565, 2.0, None),  # 15
    (-3867.417, 4.0, 1.61772),
    (-42.148, 1.2, 1.59319),
    (116.314, 1.2, None),
    (INF, 1.2, 1.59349),
    (81.561, 3.0, None),  # 20
    (40.019, 6.7, 1.53172),
    (-37.697, 1.5, 1.59319),
    (238.406, 3.118, None),
    (345.221, 1.5, 1.92286),
    (38.137, 5.3, 1.60342),  # 25
    (-123.17, 14.48, None),
    (62.684, 6.5, 1.62004),
    (-35.175, 1.5, 1.59319),
    (189.726, 4.455, None),
    (-79.833, 1.5, 1.883),  # 30
    (36.649, 8.0, 1.737999),
    (-30.82, 1.5, 1.883),
    (-167.72, 87.551189, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12372741B2/table-11")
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
lens = build(ROWS, angle=1.57)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
