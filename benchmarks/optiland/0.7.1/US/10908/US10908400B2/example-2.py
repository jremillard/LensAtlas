"""US10908400B2/example-2: zoom lens, 9 elements, 2.25 to 12.05 mm, f/1.44 to 2.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d11, d17
    1: (2.25, 1.44, 40.5, 0.93, 9.93, 5.51, 2.61),
    2: (7.38, 2.01, None, 8.4, 2.46, 3.25, 4.86),
    3: (12.05, 2.58, None, 9.37, 1.5, 1.0, 7.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -1.21833e-03, -1.82858e-05, -3.28373e-06, 1.59061e-07, -1.5262e-08),
    13: (0.0, 7.27797e-04, -7.71658e-06, -5.5971e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d11, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (17.479, 4.06, (1.7725, 49.6)),  # 1
        (-177.794, 0.6, (1.95906, 17.5)),
        (122.91, d3, None),
        (123.06, 0.4, (2.001, 29.1)),
        (4.45, 2.54, None),  # 5
        (-12.523, 0.35, (1.91082, 35.3)),
        (143.825, 0.15, None),
        (12.891, 1.6, (1.95906, 17.5)),
        (-21.209, 0.4, (1.83481, 42.7)),
        (61.424, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (4.293, 2.05, (1.76802, 49.2)),
        (-54.59, 0.52, None),
        (6.491, 0.4, (1.95906, 17.5)),
        (3.232, 0.75, None),  # 15
        (8.442, 1.31, (1.48749, 70.2)),
        (-12.106, d17, None),
        (INF, 1.1, (1.51, 60)),
        (INF, 1.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10908400B2/example-2")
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
