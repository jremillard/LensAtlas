"""US10095010B2/embodiment-2: zoom lens, 17 elements, 8.5 to 170 mm, f/2.7 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d24, d27
    1: (8.5, 2.7, 37.14, 1.03, 43.57, 13.28, 2.11, 6.79),
    2: (54.45, 3.96, 7.74, 30.59, 14.02, 0.91, 10.84, 10.42),
    3: (170.0, 4.5, 2.49, 43.25, 1.35, 0.79, 6.13, 15.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.527323, 1.30485e-05, 5.1593e-08, 2.88029e-09, -2.93057e-11, 2.02915e-13),
    16: (-0.0818409, -2.12687e-05, -8.02485e-08, 3.27136e-10, -5.43347e-12, -2.05658e-14),
    17: (-25.6428, 9.78783e-06, -5.78943e-08, 8.1615e-10, -8.99064e-12, 6.39737e-15),
}  # fmt: skip


def rows(d8, d14, d15, d24, d27):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (628.518, 1.71, (1.90366, 31.3)),  # 1
        (62.741, 1.0, None),
        (63.212, 7.46, (1.497, 81.5)),
        (-170.632, 0.15, None),
        (67.586, 4.64, (1.53775, 74.7)),  # 5
        (7465.192, 0.15, None),
        (53.915, 3.91, (1.76385, 48.5)),
        (163.85, d8, None),
        (11891.795, 0.89, (1.85135, 40.1)),
        (11.946, 7.12, None),  # 10
        (-17.253, 0.68, (1.59522, 67.7)),
        (64.849, 0.14, None),
        (42.108, 2.71, (1.92286, 18.9)),
        (-89.121, d14, None),
        (INF, d15, None),  # 15: stop
        (14.38, 4.8, (1.58313, 59.4)),
        (-71.741, 2.38, None),
        (69.289, 0.89, (1.834, 37.2)),
        (13.817, 0.91, None),
        (23.568, 3.16, (1.497, 81.5)),  # 20
        (-95.858, 6.51, None),
        (25.709, 3.72, (1.59522, 67.7)),
        (-16.166, 0.6, (1.69895, 30.1)),
        (-51.871, d24, None),
        (-147.095, 2.11, (1.95906, 17.5)),  # 25
        (-20.213, 0.85, (1.834, 37.2)),
        (14.67, d27, None),
        (50.676, 0.76, (1.80809, 22.8)),
        (17.046, 3.77, (1.60342, 38)),
        (111.069, 0.1, None),  # 30
        (20.508, 5.08, (1.497, 81.5)),
        (-34.358, 7.0, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 3.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10095010B2/embodiment-2")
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
