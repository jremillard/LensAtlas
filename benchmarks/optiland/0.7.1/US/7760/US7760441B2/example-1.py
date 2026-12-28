"""US7760441B2/example-1: zoom lens, 8 elements, 6.46 to 31.25 mm, f/3.7 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (6.46, 3.7, 32.39, 0.41, 8.59, 2.95, 4.14),
    2: (9.42, 4.69, 22.85, 1.5, 6.91, 8.12, 2.81),
    3: (14.09, 5.04, 15.14, 5.13, 4.68, 9.0, 3.91),
    4: (21.02, 5.51, 10.19, 8.49, 3.25, 11.15, 3.51),
    5: (31.25, 5.89, 6.94, 11.16, 1.4, 12.74, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.273, 1.02528e-05, 2.23537e-07, -6.92546e-09, 6.31578e-11),
    4: (-71.439, 3.06012e-04, 2.11113e-05, -1.01947e-06, 1.38358e-08),
    5: (0.975, 2.34067e-03, -1.70768e-04, 1.65358e-05, -5.19352e-07),
    10: (-4.225, 1.73712e-03, -2.15108e-04, 7.54343e-07, 6.66853e-09),
    11: (5.493, 7.36536e-04, -8.38739e-05, 5.33716e-07, 5.34934e-10),
    14: (-80.176, 1.25061e-03, -5.40302e-05, 1.77633e-06, -2.69508e-08),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (19.348, 0.8, (1.84666, 23.78)),  # 1
        (13.468, 3.07, (1.58233, 59.3)),
        (-46.885, d3, None),
        (-14.693, 0.7, (1.52542, 55.78)),
        (8.596, 2.36, None),  # 5
        (-7.064, 0.41, (1.61772, 49.81)),
        (32.985, 1.21, (1.92286, 18.9)),
        (-32.985, d8, None),
        (INF, -0.1, None),  # 9: stop
        (5.318, 2.41, (1.58233, 59.3)),  # 10
        (-9.464, 0.34, None),
        (6.861, 1.48, (1.92286, 18.9)),
        (3.451, d13, None),
        (19.426, 2.47, (1.52542, 55.78)),
        (-16.727, d15, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.59, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7760441B2/example-1")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
