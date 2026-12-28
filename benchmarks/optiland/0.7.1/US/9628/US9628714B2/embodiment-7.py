"""US9628714B2/embodiment-7: zoom lens, 12 elements, 3.1 to 30.23 mm, f/1.85 to 4.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22
    1: (3.1, 1.85, 30.14, 0.36, 11.15, 4.29, 3.41),
    2: (12.92, 2.68, 7.93, 7.93, 3.59, 2.13, 5.58),
    3: (30.23, 4.48, 3.41, 10.58, 0.93, 4.47, 3.23),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7
    15: (-0.92755, 0.0, 9.79276e-06, 0.0, 7.68687e-07),
    16: (-8.77184, 0.0, 2.69465e-05, 0.0, 0.0),
    20: (-1.3733, 4.29149e-05, 0.0, 2.12666e-06, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (39.682, 0.84, (1.84666, 23.9)),  # 1
        (13.496, 3.59, (1.6968, 55.5)),
        (-150.301, 0.12, None),
        (12.108, 1.84, (1.83481, 42.7)),
        (29.322, d5, None),  # 5
        (29.491, 0.42, (1.883, 40.8)),
        (3.528, 1.24, None),
        (20.11, 0.39, (1.83481, 42.7)),
        (7.7, 0.93, None),
        (-11.509, 0.39, (1.7725, 49.6)),  # 10
        (30.542, 0.26, None),
        (9.908, 0.89, (1.92286, 18.9)),
        (-99.647, d13, None),
        (INF, 0.99, None),  # 14: stop
        (5.592, 2.1, (1.58313, 59.4)),  # 15
        (-11.955, 0.3, None),
        (7.431, 1.23, (1.48749, 70.2)),
        (-42.954, 0.36, (1.8061, 33.3)),
        (4.822, d19, None),
        (8.665, 2.16, (1.58313, 59.4)),  # 20
        (-4.652, 0.36, (1.84666, 23.9)),
        (-8.722, d22, None),
        (INF, 1.44, (1.51633, 64.1)),
        (INF, 1.07, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9628714B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
