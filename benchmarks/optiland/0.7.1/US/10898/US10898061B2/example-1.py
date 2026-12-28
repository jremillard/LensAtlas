"""US10898061B2/example-1: endoscope zoom lens at two positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [  # f, F-number, half field, object distance, d6, d14, d19
    (1.29, 9, 70.7, 13.08, 1.658, 0.765, 0.00004),
    (1.77, 11.2, 40.6, 2.43, 0.218, 2.205, 0.000072),
]


def rows(d6, d14, d19):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 19."""
    return [
        (INF, 0.46, (1.883, 40.8)),
        (1.812, 0.801, None),
        (-1.681, 0.805, (1.80611, 40.7)),
        (-2.106, 0.058, None),
        (1.85, 0.378, (1.7495, 35.3)),
        (2.299, d6, None),
        (INF, 0.092, None),
        (2.231, 0.345, (1.804, 46.6)),
        (6.668, 0.058, None),
        (1.84, 0.396, (1.883, 40.8)),
        (1.365, 0.416, None),
        (-10.619, 0.345, (1.84666, 23.8)),
        (2.083, 0.671, (1.72916, 54.7)),
        (-1.834, d14, None),
        (5.034, 0.46, (1.72916, 54.7)),
        (16.258, 0.779, None),
        (INF, 1.0, (1.51407, 73.4)),
        (INF, 0.25, (1.51, 63.0)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance):
    lens = Optic("US10898061B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 7,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, f_number, angle, distance, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle, distance)
    out[f"f_{n}"] = value(lens.paraxial.f2())
    # The chief ray leaves the object at the half field angle. Optiland places the point of a near
    # object with the paraxial entrance pupil, and the real chief ray from there has another angle.
    # So the ray is traced with the object at infinity: at this angle only one ray meets the center
    # of the stop.
    lens = build(rows(*spaces), focal / f_number, angle, INF)
    lens.ray_tracer.set_aiming("robust")
    out[f"ih_{n}"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
