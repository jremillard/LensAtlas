"""US8988782B2/example-7: zoom lens, 8 elements, 3.31 to 18.83 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.31, 2.88, 44.9, 16.71, 0.37, 1.57, 4.23),
    2: (10.89, 4.48, 19.59, 2.52, 7.63, 3.68, 4.44),
    3: (18.83, 6.08, 11.63, 0.59, 9.41, 12.58, 3.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (27044.9, -1.29136e-04, 3.58661e-06, -5.50118e-08, 2.35504e-10),
    2: (-1.73888, 9.66331e-04, -1.23088e-05, 3.04529e-07, -6.98689e-09),
    6: (-0.307844, -2.47442e-04, -1.5666e-05, 2.11722e-06, -2.44666e-07),
    7: (23826.0, 4.60256e-04, -8.77407e-06, 1.21923e-06, -2.78154e-07),
    12: (0.153751, -1.0595e-04, -3.53891e-05, 1.9372e-06, -1.32949e-07),
    17: (12.4583, 3.85588e-04, -1.35466e-05, 6.68126e-07, -9.48034e-09),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (1410.574, 0.7, (1.85135, 40.1)),  # 1
        (4.55, 2.47, None),
        (10.222, 1.4, (2.14352, 17.8)),
        (18.28, d4, None),
        (INF, -0.3, None),  # 5
        (6.747, 1.82, (1.83441, 37.3)),
        (-742.861, 0.2, None),
        (7.177, 0.89, (1.497, 81.5)),
        (24.357, 0.4, (1.92286, 20.9)),
        (4.941, 1.02, None),  # 10
        (-27.497, 1.04, (1.55332, 71.7)),
        (-5.89, 0.5, None),
        (INF, d13, None),  # 13: stop
        (25.48, 0.7, (1.48749, 70.2)),
        (11.353, d15, None),  # 15
        (19.674, 1.58, (1.58313, 59.4)),
        (-24.556, d17, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.3, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8988782B2/example-7")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
