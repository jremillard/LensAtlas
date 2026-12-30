"""Zoom lens, 11 elements, 29 to 130 mm, f/3.5 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (27.49, 11.81, 5.675113),
    2: (7.52, 6.86, 29.288441),
    3: (0.96, 1.16, 77.951548),
}


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (-77.07, 1.5, 1.883),  # 1
        (29.44, 1.0, None),
        (31.42, 4.0, 1.75604),
        (357.03, d4, None),
        (39672.43, 2.6, 1.497),  # 5
        (-47.44, 0.16, None),
        (36.47, 3.06, 1.51742),
        (-44.83, 1.02, 1.84666),
        (-296.19, 0.15, None),
        (14.08, 3.6, 1.617),  # 10
        (59.97, 2.5, None),
        (INF, 0.7, None),
        (-162.46, 2.04, 1.834),
        (13.69, 1.22, None),
        (27.89, 2.6, 1.62045),  # 15
        (-33.64, d16, None),
        (-47.63, 3.0, 1.5927),
        (-18.09, 2.44, None),
        (-17.4, 1.2, 1.72916),
        (-62.93, 4.33, None),  # 20
        (-16.74, 1.2, 1.48749),
        (-36.6, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5319405A/numerical-example-1")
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
