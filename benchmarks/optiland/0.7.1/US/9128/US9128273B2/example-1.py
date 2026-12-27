"""US9128273B2/example-1: compact camera zoom at five positions. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic
from scipy.optimize import brentq

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18
    "wide": (5.15, 3.24, 32.91, 0.35, 12.34, 5.75, 2.88),
    "middle": (13.89, 4.14, 15.44, 5.48, 4.42, 8.21, 5.37),
    "tele": (38.80, 7.00, 5.70, 8.53, 0.70, 23.34, 2.42),
    "zoom4": (7.29, 3.57, 26.49, 1.59, 8.45, 6.24, 4.09),
    "zoom5": (30.65, 6.06, 7.21, 8.23, 1.73, 19.10, 2.51),
}

IMAGE_HEIGHTS = {"wide": 3.33, "middle": 3.84, "tele": 3.88}

ASPHERES = {  # K, A4, A6, A8
    11: (-7.30686e-01, -1.41734e-04, -2.78678e-05, -1.53266e-06),
    12: (-2.51101e00, 2.11418e-04, -5.24388e-05, 0.0),
}


def rows(d3, d9, d16, d18):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 20."""
    return [
        (15.849, 0.50, (1.95906, 17.5)),
        (11.331, 2.40, (1.88300, 40.8)),
        (76.277, d3, None),
        (104.702, 0.40, (1.88300, 40.8)),
        (5.139, 2.50, None),
        (-13.411, 0.40, (1.77250, 49.6)),
        (51.374, 0.10, None),
        (12.872, 1.10, (1.95906, 17.5)),
        (115.965, d9, None),
        (INF, -0.40, None),
        (4.548, 1.55, (1.76802, 49.2)),
        (-38.972, 0.20, None),
        (INF, 0.00, None),
        (5.907, 0.40, (1.92286, 18.9)),
        (3.299, 1.00, None),
        (INF, d16, None),
        (10.381, 1.75, (1.60311, 60.6)),
        (76.104, d18, None),
        (INF, 1.00, (1.51633, 64.1)),
        (INF, 1.00, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, last=20, stop=10, epd=0.1, angle=0.0):
    lens = Optic("US9128273B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, number in enumerate(range(first, last + 1), start=1):
        radius, thickness, glass = table[number - 1]
        extra = {}
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=number == stop,
            **extra,
        )
    lens.surfaces.add(index=last - first + 2)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    largest = 1.25 * angle  # distortion moves the field angle for the printed image height
    lens = build(rows(*spaces), epd=focal / f_number, angle=largest)
    lens.ray_tracer.set_aiming("robust")
    f = value(lens.paraxial.f2())
    out[f"f_{name}"] = f
    # Without the glass block, the paraxial focus is the back focus in air.
    front = build(rows(*spaces), last=18, epd=focal / f_number)
    y, u = front.paraxial.marginal_ray()
    out[f"bf_{name}"] = -value(y[-2]) / value(u[-2])
    if name in IMAGE_HEIGHTS:
        height = IMAGE_HEIGHTS[name]
        real = brentq(
            lambda a: abs(value(lens.trace_generic(0, a / largest, 0, 0, D).y)) - height,
            0.5 * angle,
            largest,
        )
        out[f"dist_{name}"] = 100 * (height / (f * math.tan(math.radians(real))) - 1)

table = rows(*POSITIONS["wide"][3:])
for unit, (first, last) in enumerate(((1, 3), (4, 9), (11, 15), (17, 18)), start=1):
    out[f"f_unit{unit}"] = value(build(table, first, last, stop=first).paraxial.f2())
print(json.dumps(out))
