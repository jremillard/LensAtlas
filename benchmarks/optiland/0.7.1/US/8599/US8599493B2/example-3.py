"""US8599493B2/example-3: zoom lens, 14 elements, 3.64 to 53 mm, f/1.65 to 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d11, d17, d22, d27, d29
    1: (3.64, 1.65, 39.47, 0.7, 32.5, 7.57, 6.33, 0.4063),
    2: (21.83, 2.68, 7.83, 23.81, 9.39, 3.45, 10.45, 0.4044),
    3: (53.0, 3.0, 3.24, 31.11, 2.1, 8.22, 5.68, 0.394085),
}

ASPHERES = {  # surface: K, A3, A4, ... A9
    19: (-0.809567, 7.14042e-05, 0.0, 1.01603e-05, 0.0, -4.78829e-08, 0.0, -2.63154e-11),
    20: (0.0, 9.5006e-05, 0.0, 1.68164e-05, 0.0, -3.07357e-07, 0.0, 1.98316e-09),
}  # fmt: skip


def rows(d11, d17, d22, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (76.332, 1.8, (1.84666, 23.9)),  # 1
        (36.157, 8.51, None),
        (-121.701, 3.39, (1.48749, 70.2)),
        (-61.069, 2.39, None),
        (-38.575, 1.7, (1.8061, 33.3)),  # 5
        (-417.343, 5.9, (1.7725, 49.6)),
        (-47.0, 0.2, None),
        (59.328, 6.28, (1.60311, 60.6)),
        (-100.922, 0.15, None),
        (30.748, 4.08, (1.60311, 60.6)),  # 10
        (93.476, d11, None),
        (65.859, 0.7, (1.83481, 42.7)),
        (7.655, 4.5, None),
        (-25.619, 0.6, (1.804, 46.6)),
        (20.38, 0.42, None),  # 15
        (15.991, 2.28, (1.92286, 18.9)),
        (266.78, d17, None),
        (INF, 0.8, None),  # 18: stop
        (9.028, 3.72, (1.58313, 59.4)),
        (-303.038, 1.83, None),  # 20
        (17.693, 0.7, (1.834, 37.2)),
        (8.225, d22, None),
        (12.989, 3.19, (1.60311, 60.6)),
        (-28.3, 0.15, None),
        (22.938, 2.81, (1.60311, 60.6)),  # 25
        (-10.452, 0.6, (1.84666, 23.9)),
        (75.069, d27, None),
        (INF, 4.2, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8599493B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
