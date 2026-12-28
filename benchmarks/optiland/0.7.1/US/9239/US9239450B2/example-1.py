"""US9239450B2/example-1: zoom lens, 13 elements, 3.81 to 36.88 mm, f/1.85 to 2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d23, d26
    1: (3.81, 1.85, 34.67, 0.89, 22.96, 5.45, 5.19),
    2: (5.91, 2.16, 22.93, 7.24, 16.6, 3.91, 6.72),
    3: (36.88, 2.88, 4.7, 22.08, 1.76, 3.5, 7.13),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (-0.917104, 4.1971e-06, 1.71587e-07, -1.29887e-09),
    22: (-1.08261, -7.66519e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (-63.208, 1.5, (1.84666, 23.9)),  # 1
        (51.331, 1.73, None),
        (1468.263, 3.18, (1.60311, 60.6)),
        (-55.161, 0.16, None),
        (43.32, 4.51, (1.804, 46.6)),  # 5
        (-87.75, 0.14, None),
        (27.022, 2.64, (1.7725, 49.6)),
        (60.837, d8, None),
        (105.593, 0.8, (1.83481, 42.7)),
        (6.455, 2.77, None),  # 10
        (-36.862, 0.7, (1.83481, 42.7)),
        (71.649, 0.8, None),
        (-19.965, 0.6, (1.804, 46.6)),
        (41.334, 0.47, None),
        (21.352, 1.79, (1.92286, 18.9)),  # 15
        (-42.672, d16, None),
        (INF, 2.44, None),  # 17: stop
        (10.555, 2.81, (1.58313, 59.4)),
        (-80.035, 5.19, None),
        (-85.967, 0.7, (1.76182, 26.5)),  # 20
        (12.102, 0.26, None),
        (16.137, 2.33, (1.58313, 59.4)),
        (-23.033, d23, None),
        (11.593, 2.98, (1.60311, 60.6)),
        (-18.419, 0.7, (1.92286, 18.9)),  # 25
        (-61.971, d26, None),
        (INF, 2.16, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9239450B2/example-1")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
