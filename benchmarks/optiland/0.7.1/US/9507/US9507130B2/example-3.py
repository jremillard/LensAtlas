"""US9507130B2/example-3: zoom lens, 9 elements, 4.64 to 17.82 mm, f/2.04 to 4.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.64, 2.04, 41.77, 18.06, 3.28, 2.56, 1.8),
    2: (9.01, 3.19, None, 9.84, 1.52, 13.31, 1.04),
    3: (17.82, 4.72, None, 1.09, 4.36, 19.78, 0.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.17786e-05, -3.30929e-07, 1.23452e-08, -1.72009e-10),
    2: (-0.465, -2.96348e-04, -4.41306e-07, -2.63099e-08, 0.0),
    8: (-0.725, -2.99334e-05, -1.72903e-07, 0.0, 0.0),
    9: (0.0, 2.15653e-04, -1.96806e-06, 1.36225e-08, 0.0),
    17: (0.0, -6.32012e-05, 3.5336e-07, 2.05889e-09, 0.0),
    19: (0.0, 1.48095e-03, -3.95167e-05, 5.24751e-07, 0.0),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (-35.285, 0.7, (1.7432, 49.34)),  # 1
        (7.275, 2.39, None),
        (INF, 9.8, (1.83481, 42.71)),
        (INF, 0.2, None),
        (23.911, 1.44, (1.92286, 18.9)),  # 5
        (50.026, d6, None),
        (INF, 0.5, None),  # 7: stop
        (9.335, 2.3, (1.58313, 59.38)),
        (-21.315, 0.2, None),
        (8.44, 2.12, (1.51633, 64.14)),  # 10
        (14.959, 0.5, (1.84666, 23.78)),
        (6.22, 1.26, None),
        (435.767, 0.51, (1.61772, 49.81)),
        (10.646, 2.1, (1.51633, 64.14)),
        (-13.062, d15, None),  # 15
        (22.013, 0.7, (1.51633, 64.14)),
        (7.384, d17, None),
        (23.74, 2.7, (1.58313, 59.38)),
        (-10.127, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9507130B2/example-3")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
