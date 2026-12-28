"""US8526120B2/embodiment-5: zoom lens, 23 elements, 8.8 to 12.62 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24
    1: (8.8, 1.9, 32.01, 3.39, 234.91, 3.54),
    2: (24.99, 1.9, 12.41, 76.44, 151.46, 13.95),
    3: (70.95, 1.9, 4.43, 117.39, 95.3, 29.15),
    4: (201.45, 1.95, 1.56, 139.65, 50.78, 51.42),
    5: (572.0, 3.3, 0.55, 151.4, 5.5, 84.95),
    6: (12.62, 1.9, 23.55, 33.39, 201.76, 6.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (-0.957673, 3.52225e-08, -2.48997e-11, 3.23822e-14, -7.51296e-18, 1.56309e-21),
}  # fmt: skip


def rows(d10, d17, d24):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (448.419, 4.0, (1.801, 35)),  # 1
        (212.684, 0.85, None),
        (211.447, 24.52, (1.43387, 95.1)),
        (6849.858, 18.32, None),
        (257.592, 21.59, (1.43387, 95.1)),  # 5
        (-2037.002, 0.25, None),
        (248.784, 15.76, (1.43875, 94.9)),
        (3052.907, 0.99, None),
        (145.384, 10.81, (1.456, 90.3)),
        (219.063, d10, None),  # 10
        (3865.185, 2.0, (2.0033, 28.3)),
        (41.625, 8.74, None),
        (-65.788, 1.9, (1.834, 37.2)),
        (305.044, 4.78, None),
        (-55.103, 1.9, (1.762, 40.1)),  # 15
        (81.848, 7.67, (1.92286, 18.9)),
        (-76.288, d17, None),
        (324.833, 7.08, (1.5924, 68.3)),
        (-127.525, 0.2, None),
        (138.031, 6.82, (1.497, 81.5)),  # 20
        (-340.503, 0.2, None),
        (68.786, 2.5, (1.80515, 25.5)),
        (42.833, 12.66, (1.497, 81.5)),
        (807.348, d24, None),
        (INF, 3.08, None),  # 25: stop
        (-71.873, 1.8, (1.816, 46.6)),
        (65.233, 5.93, (1.80809, 22.8)),
        (-348.521, 9.47, None),
        (-123.362, 3.6, (1.816, 46.6)),
        (38.29, 14.61, (1.78472, 25.7)),  # 30
        (114.237, 15.0, None),
        (5487.241, 9.1, (1.48749, 70.2)),
        (-47.51, 0.53, None),
        (-391.597, 2.1, (1.80518, 25.4)),
        (82.401, 8.93, (1.48749, 70.2)),  # 35
        (-51.883, 0.2, None),
        (-801.568, 8.23, (1.51823, 58.9)),
        (-41.352, 2.1, (1.834, 37.2)),
        (-91.402, 1.23, None),
        (58.749, 7.61, (1.51633, 64.1)),  # 40
        (-685.478, 5.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 15.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526120B2/embodiment-5")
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
