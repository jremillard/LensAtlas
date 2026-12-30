"""Telephoto lens, 21 elements, 780 mm, f/5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 134.483

ROWS = [  # radius, thickness, index
    (278.114, 11.437, 1.433837),  # 1
    (-9931.397, 0.536, None),
    (118.79, 17.646, 1.433837),
    (411.233, 88.454, None),
    (80.169, 11.75, 1.437001),  # 5
    (-7177.582, 2.8, 1.90265),
    (70.344, 1.582, None),
    (75.393, 9.074, 1.437001),
    (609.803, 23.491, None),
    (149.143, 7.987, 1.66382),  # 10
    (-111.061, 1.8, 1.83481),
    (276.625, 15.689, None),
    (INF, 16.594, None),
    (-2132.794, 1.4, 1.48749),
    (59.025, 34.974, None),  # 15
    (-100.905, 3.0, 1.552981),
    (-67.183, 1.5, None),
    (913.713, 3.8, 1.58144),
    (-64.402, 1.2, 1.59319),
    (77.939, 2.7, None),  # 20
    (-251.245, 1.2, 1.59349),
    (144.773, 2.0, None),
    (48.967, 7.712, 1.58144),
    (-36.112, 1.6, 1.59319),
    (2585.012, 8.971, None),  # 25
    (-64.468, 1.6, 1.92286),
    (41.597, 7.601, 1.62004),
    (-60.377, 5.315, None),
    (118.399, 9.843, 1.737999),
    (-31.787, 1.6, 1.59349),  # 30
    (-65.797, 5.539, None),
    (-61.04, 1.6, 1.883),
    (62.377, 9.44, 1.737999),
    (-36.957, 1.6, 1.883),
    (-146.016, 72.384536, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12372741B2/table-7")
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
