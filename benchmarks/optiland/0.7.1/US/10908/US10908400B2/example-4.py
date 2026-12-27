"""US10908400B2/example-4: zoom lens, 9 elements, 2.12 to 11.35 mm, f/1.42 to 2.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.12, 1.42, 42.5, 1.81, 9.87, 8.75, 1.58),
    2: (7.26, 1.99, None, 11.11, 0.57, 5.08, 5.25),
    3: (11.35, 2.57, None, 10.67, 1.01, 1.4, 8.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -9.52184e-04, -2.14554e-05, 9.1037e-07, -1.04537e-07, 1.13956e-09),
    12: (0.0, 6.01782e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (29.819, 3.08, (1.7725, 49.6)),  # 1
        (-202.547, 0.7, (1.95906, 17.5)),
        (898.16, d3, None),
        (-432.245, 0.4, (1.91082, 35.3)),
        (4.608, 2.11, None),  # 5
        (-11.549, 0.35, (1.76493, 50.2)),
        (34.272, 0.33, None),
        (13.264, 1.02, (1.95906, 17.5)),
        (-322.579, d9, None),
        (INF, d10, None),  # 10: stop
        (4.929, 2.8, (1.55332, 71.7)),
        (-12.322, 0.15, None),
        (5.964, 2.16, (1.51145, 55.9)),
        (-22.561, 0.35, (2.00087, 26.8)),
        (3.769, 1.05, None),  # 15
        (6.6, 1.7, (1.68035, 41.9)),
        (-12.764, d17, None),
        (INF, 1.1, (1.51633, 64.1)),
        (INF, 1.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-4")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
