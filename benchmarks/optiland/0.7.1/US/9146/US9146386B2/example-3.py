"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d31, d37
    1: (2.29727, 11.85041, 15.03736, 0.500238),
    2: (12.34224, 6.39808, 19.9821, 0.500371),
    3: (16.45053, 0.86562, 28.80352, 0.500736),
}


def rows(d5, d12, d31, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (125.1574, 2.5, 1.51823),  # 1
        (-84.3301, 0.1, None),
        (28.3895, 1.1, 1.7847),
        (18.9466, 4.4, 1.49782),
        (419.5247, d5, None),  # 5
        (-223.8932, 0.8, 1.741),
        (27.9983, 1.1, None),
        (-41.3655, 0.8, 1.741),
        (12.3312, 2.0, 1.84666),
        (160.764, 1.2, None),  # 10
        (-21.0724, 0.8, 1.741),
        (459.44, d12, None),
        (INF, 0.42422, None),
        (122.4843, 2.0, 1.5168),
        (-28.4773, 4.54719, None),  # 15
        (27.1989, 2.8, 1.49782),
        (-15.549, 0.8, 1.801),
        (-56.2214, 0.1, None),
        (12.4713, 2.4, 1.51742),
        (-468.0896, 1.7, None),  # 20
        (-438.842, 0.8, 1.84666),
        (28.7077, 1.6, 1.48749),
        (-69.412, 2.6225, None),
        (112.2112, 2.0, 1.80518),
        (-15.9263, 0.5, 1.8044),  # 25
        (15.8839, 1.4, None),
        (INF, 2.3924, None),
        (24.2073, 2.1, 1.64769),
        (-21.1678, 1.1, None),
        (-9.8464, 1.0, 1.795),  # 30
        (-27.4317, d31, None),
        (INF, 0.5, 1.5168),
        (INF, 4.6, None),
        (INF, 1.87, 1.5168),
        (INF, 0.3, None),  # 35
        (INF, 0.7, 1.5168),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9146386B2/example-3")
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
