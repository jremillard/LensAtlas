"""US7599125B2/example-2: zoom lens, 11 elements, 5.09 to 17.66 mm, f/2.86 to 5.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d20, d22
    1: (5.09, 2.86, 41.47, 0.6, 8.98, 7.47, 2.91, 2.82),
    2: (9.48, 3.54, None, 6.0, 3.56, 5.18, 5.23, 2.8),
    3: (17.66, 5.2, None, 9.01, 0.6, 1.0, 9.61, 2.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.89429e-05, 9.66816e-07, 5.12267e-09, -3.89395e-14),
    7: (0.0, -2.04092e-05, 8.7699e-07, 1.84486e-08, -3.23636e-10),
    8: (0.0, 5.75214e-04, -3.12455e-05, 1.54493e-06, -3.04544e-08),
    9: (0.0, 4.49623e-04, -3.71061e-05, 2.28224e-06, -5.38299e-08),
    14: (0.0, -8.38654e-04, -1.48378e-09, -1.51482e-06, -4.12714e-08),
    15: (0.0, -1.67551e-04, 1.12879e-05, -2.65748e-06, 2.14781e-08),
    22: (0.0, -2.17795e-04, 8.27428e-06, -2.32055e-07, 2.99343e-11),
}  # fmt: skip


def rows(d7, d12, d13, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (65.925, 0.5, (2.00069, 25.46)),  # 1
        (9.3, 2.4, None),
        (INF, 8.2, (1.90366, 31.31)),
        (INF, 1.0, (1.90366, 31.31)),
        (-277.51, 0.15, None),  # 5
        (26.733, 2.4, (1.77377, 47.17)),
        (-14.521, d7, None),
        (-11.71, 0.8, (1.83481, 42.71)),
        (36.351, 0.35, None),
        (180.299, 1.9, (1.92286, 20.88)),  # 10
        (-14.153, 0.6, (1.883, 40.76)),
        (-225.703, d12, None),
        (INF, d13, None),  # 13: stop
        (8.244, 2.83, (1.497, 81.54)),
        (-13.762, 0.15, None),  # 15
        (46.334, 2.69, (1.497, 81.54)),
        (-13.419, 0.15, None),
        (9.128, 2.98, (1.497, 81.54)),
        (-27.839, 0.55, (2.00069, 25.46)),
        (4.439, d20, None),  # 20
        (27.202, 1.7, (1.80486, 24.73)),
        (-26.164, d22, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7599125B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
