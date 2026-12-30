"""Telephoto lens, 22 elements, 779.95 mm, f/5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 134.474

ROWS = [  # radius, thickness, index
    (267.172, 12.157, 1.433837),  # 1
    (-3942.417, 0.536, None),
    (129.878, 14.435, 1.433837),
    (334.092, 69.154, None),
    (130.441, 3.0, 1.883),  # 5
    (71.048, 15.415, 1.437001),
    (408.661, 1.0, None),
    (90.71, 16.409, 1.437001),
    (-185.763, 2.8, 1.48749),
    (138.066, 19.365, None),  # 10
    (88.996, 5.626, 1.66382),
    (214.056, 2.1, 1.883),
    (78.689, 29.715, None),
    (INF, 14.482, None),
    (16674.224, 1.4, 1.48749),  # 15
    (64.208, 29.48, None),
    (-116.01, 3.0, 1.552981),
    (-69.086, 1.5, None),
    (-644.448, 4.5, 1.61266),
    (-48.05, 1.2, 1.59319),  # 20
    (72.757, 2.7, None),
    (-880.699, 1.2, 1.59349),
    (104.682, 2.0, None),
    (40.326, 7.576, 1.58144),
    (-39.781, 1.6, 1.59319),  # 25
    (960.48, 2.513, None),
    (-280.01, 1.6, 1.92286),
    (34.99, 5.733, 1.62004),
    (-146.116, 9.399, None),
    (73.204, 7.919, 1.62004),  # 30
    (-32.773, 1.6, 1.59319),
    (-531.178, 2.818, None),
    (-112.016, 1.6, 1.883),
    (37.168, 9.936, 1.737999),
    (-32.206, 1.6, 1.883),  # 35
    (-153.819, 76.370187, None),  # 36
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12372741B2/table-8")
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
