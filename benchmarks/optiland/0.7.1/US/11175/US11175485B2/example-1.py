"""US11175485B2/example-1: 18-element zoom lens at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = [  # focal length, F-number, half field, d5, d13, d25, d29, d33
    (72.1, 4.49, 16.98, 6.204, 30, 2.18, 21.418, 39.118101),
    (100, 4.86, 12.24, 21.15, 22.666, 3.742, 19.856, 46.450932),
    (292, 5.88, 4.22, 61.895, 2, 3.895, 19.703, 67.123012),
]


def rows(d5, d13, d25, d29, d33):
    """(radius, thickness, (index, Abbe number)) for surfaces 1 to 33."""
    return [
        (109.487, 4.6, (1.48749, 70.31)),
        (INF, 0.2, None),
        (101.18, 1.8, (1.62004, 36.4)),
        (49.8109, 7.2, (1.497, 81.61)),
        (385.8166, d5, None),
        (176.0187, 1.7, (1.6968, 55.52)),
        (31.368, 5.15, None),
        (32.6087, 5.5, (1.78472, 25.64)),
        (-129.7634, 1.447, None),
        (-415.4105, 1.3, (1.7725, 49.62)),
        (34.3083, 4.3, None),
        (-33.1502, 1.2, (1.85026, 32.35)),
        (-203.5644, d13, None),
        (70.904, 1.2, (1.801, 34.92)),
        (30.2785, 5.9, (1.64, 60.2)),
        (-70.1396, 1.5, None),
        (34.0885, 6, (1.48749, 70.31)),
        (-42.6106, 1.3, (1.8061, 40.97)),
        (401.2557, 2.7, None),
        (INF, 14.11, None),  # stop
        (350, 1.2, (1.834, 37.18)),
        (30.1592, 4.8, (1.5168, 63.88)),
        (-94.9908, 0.2, None),
        (66.3243, 2.8, (1.801, 34.92)),
        (-132.5118, d25, None),
        (-92.0997, 2.2, (1.80518, 25.45)),
        (-44.009, 6.5, None),
        (-36.9702, 1, (1.7725, 49.62)),
        (68.3346, d29, None),
        (-24.5, 1.4, (1.62004, 36.4)),
        (-41.1519, 0.2, None),
        (106, 3.8, (1.67003, 47.14)),
        (-106, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angles):
    lens = Optic("US11175485B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 20,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for angle in angles:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for number, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, (0, angle))
    lens.ray_tracer.set_aiming("robust")
    out[f"f_{number}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{number}"] = -value(y[-2]) / value(u[-2])
    if number == 1:
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
