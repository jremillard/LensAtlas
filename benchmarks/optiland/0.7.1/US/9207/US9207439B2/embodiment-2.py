"""US9207439B2/embodiment-2: zoom lens, 24 elements, 20 to 100 mm, f/2.76 to 2.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d19, d21, d24
    1: (20.0, 2.76, 36.5, 0.33, 13.2, 41.89, 11.4),
    2: (69.46, 2.77, 12.03, 47.29, 9.42, 3.85, 6.26),
    3: (100.0, 2.77, 8.42, 54.93, 2.0, 7.88, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (9.4977, 1.41404e-07, -8.11081e-11, -8.91733e-14, 9.07733e-18, 1.22996e-20, -3.34625e-24, -2.85941e-27),
    7: (-10.1535, 2.41448e-08, -8.83432e-11, 9.1568e-14, 1.31238e-17, -6.30445e-20, 4.91891e-23, -1.2934e-26),
}  # fmt: skip


def rows(d15, d19, d21, d24):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (152.946, 2.7, (1.7725, 49.6)),  # 1
        (42.913, 21.97, None),
        (-290.72, 2.2, (1.6968, 55.5)),
        (198.244, 5.1, None),
        (92.19, 8.05, (1.92286, 18.9)),  # 5
        (183.852, 1.5, None),
        (129.463, 8.07, (1.60311, 60.6)),
        (-469.585, 13.91, None),
        (193.883, 1.4, (1.84666, 23.8)),
        (53.705, 13.59, (1.497, 81.5)),  # 10
        (-915.793, 0.2, None),
        (153.823, 6.07, (1.497, 81.5)),
        (-2497.182, 0.2, None),
        (179.148, 9.55, (1.7725, 49.6)),
        (-116.727, d15, None),  # 15
        (100.91, 1.2, (1.7725, 49.6)),
        (32.733, 5.88, None),
        (-70.95, 1.2, (1.72916, 54.7)),
        (68.926, d19, None),
        (99.693, 2.74, (1.71736, 29.5)),  # 20
        (-260.213, d21, None),
        (-32.225, 1.0, (1.7725, 49.6)),
        (53.944, 4.39, (1.92286, 18.9)),
        (-115.09, d24, None),
        (INF, 1.5, None),  # 25: stop
        (476.468, 3.27, (1.7725, 49.6)),
        (-84.289, 0.15, None),
        (87.373, 3.1, (1.7725, 49.6)),
        (-1009.541, 0.15, None),
        (46.739, 6.54, (1.48749, 70.2)),  # 30
        (-57.076, 1.0, (1.84666, 23.8)),
        (55.202, 10.85, None),
        (45.838, 5.25, (1.72916, 54.7)),
        (-110.502, 0.1, None),
        (56.345, 4.64, (1.48749, 70.2)),  # 35
        (-75.036, 1.0, (1.80518, 25.4)),
        (35.746, 8.23, None),
        (41.815, 7.0, (1.80809, 22.8)),
        (-35.739, 1.0, (1.64, 60.1)),
        (28.73, 3.88, None),  # 40
        (36.58, 7.98, (1.497, 81.5)),
        (-25.203, 1.0, (2.00069, 25.5)),
        (-78.734, 50.07, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9207439B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
