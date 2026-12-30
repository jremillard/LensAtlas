"""Zoom lens, 16 elements, 72.002 to 291.564 mm, f/4.53 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 22
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (10.3241, 37.6191, 4.4565, 34.514301),
    2: (28.7059, 23.8012, 9.1277, 36.58819),
    3: (35.0912, 3.0598, 11.4585, 63.495231),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (54.9217, 6.298, 1.603),  # 1
        (199.3121, 0.1, None),
        (61.8016, 2.0, 1.834),
        (34.3348, 10.4962, 1.437),
        (16937.455, d5, None),  # 5
        (-156.57, 1.2231, 1.618),
        (20.34, 4.2449, 1.84666),
        (33.0433, 3.7825, None),
        (-36.7097, 1.1, 1.59319),
        (193.9897, d10, None),  # 10
        (122.8024, 3.2464, 1.603),
        (-60.9498, d12, None),
        (32.7143, 4.1543, 1.48749),
        (-266.5768, 0.1, None),
        (32.5811, 4.7013, 1.54814),  # 15
        (-62.0598, 1.1333, 1.90265),
        (16.5723, 5.5149, 1.59319),
        (-229.1006, 2.0, None),
        (-186.6144, 0.9, 1.7725),
        (19.269, 2.9239, 1.90265),  # 20
        (44.2491, 13.4791, None),
        (INF, 1.0, None),
        (78.398, 3.4724, 1.51742),
        (-28.4974, 12.23, None),
        (-26.0621, 1.0, 1.804),  # 25
        (27.9501, 2.0978, 1.68893),
        (-80.507, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9759898B2/example-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
