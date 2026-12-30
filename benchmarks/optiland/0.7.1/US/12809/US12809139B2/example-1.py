"""Zoom lens, 19 elements, 16.48 to 291 mm, f/3.6 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d21, d30, d34
    1: (4.57778, 1.5, 38.9747, 9.518, 9.7861, 17.719494),
    2: (12.9823, 45.2944, 13.8131, 4.1882, 49.0921, 17.728823),
    3: (42.1739, 83.489, 2.0, 2.0, 70.3574, 17.721013),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 3.52436e-05, -2.46569e-07, 5.14679e-10, 0.0),
    12: (0.0, 2.39096e-05, -2.67116e-07, 5.57472e-10, 0.0),
    21: (0.0, -6.52626e-06, -1.29238e-08, 1.65231e-10, -9.71037e-13),
    26: (0.0, -6.03584e-05, -7.07509e-08, 4.54929e-09, -7.71649e-12),
    27: (0.0, 2.01084e-05, 9.24124e-08, 3.77026e-09, 0.0),
    30: (0.0, -2.94084e-06, -5.49183e-08, 6.4751e-10, 1.74859e-12),
}  # fmt: skip


def rows(d5, d12, d21, d30, d34):
    """Surfaces 1 to 34: radius, thickness, index."""
    return [
        (109.3687, 1.55, 1.8061),  # 1
        (66.0813, 7.3019, 1.437),
        (917.2712, 0.15, None),
        (82.8968, 5.6553, 1.59282),
        (1226.6732, d5, None),  # 5
        (843.3064, 0.9, 1.95375),
        (17.1873, 5.8777, None),
        (-45.3866, 0.9, 1.59282),
        (38.8278, 5.0211, 1.80809),
        (-36.192, 0.3622, None),  # 10
        (-31.2704, 1.0, 1.7645),
        (-229.1745, d12, None),
        (INF, 1.0001, None),
        (28.4864, 3.6144, 1.57135),
        (-74.0294, 0.15, None),  # 15
        (24.8293, 3.772, 1.497),
        (-153.8358, 0.9, 2.001),
        (74.5606, 3.2487, None),
        (-37.9845, 2.1147, 1.6727),
        (-22.6649, 0.9, 1.59201),  # 20
        (83.3308, d21, None),
        (15.8733, 6.5868, 1.437),
        (-34.9701, 0.1501, None),
        (-71.3746, 0.9, 2.001),
        (47.4713, 0.3441, None),  # 25
        (41.9483, 3.8875, 1.59201),
        (-28.4619, 1.5, None),
        (-35.2496, 2.6194, 1.75211),
        (-19.1229, 0.9, 1.61881),
        (100.5407, d30, None),  # 30
        (58.0854, 0.9, 2.001),
        (34.6895, 2.1291, None),
        (49.4291, 3.9521, 1.51742),
        (-537.84, d34, None),  # 34
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US12809139B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=43.565)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
