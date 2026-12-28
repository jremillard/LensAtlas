"""US9097880B2/example-1: zoom lens, 7 elements, 18.2 to 46.35 mm, f/3.61 to 6.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11, d15, d19
    1: (18.2, 3.61, 36.83, 20.69, 1.77, 10.74, 8.38, 0.490014),
    2: (32.56, 5.04, 22.71, 7.19, 1.09, 10.86, 16.68, 0.48413),
    3: (46.35, 6.47, 16.39, 2.83, 0.42, 10.23, 25.72, 0.463472),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.05597e-06, 1.25558e-07, -1.50164e-09, 6.60752e-12),
    6: (0.0, -7.49169e-05, -3.83056e-07, -5.11542e-09, 0.0),
    7: (0.0, 9.58427e-06, 0.0, 0.0, 0.0),
    14: (0.0, -6.87375e-06, -1.8728e-07, 2.83233e-09, 0.0),
}  # fmt: skip


def rows(d4, d5, d11, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (630.93, 2.0, (1.85135, 40.1)),  # 1
        (14.274, 2.71, None),
        (16.615, 2.7, (1.92286, 20.9)),
        (28.019, d4, None),
        (INF, d5, None),  # 5: stop
        (9.988, 2.8, (1.59201, 67)),
        (57.271, 0.86, None),
        (18.862, 0.9, (1.84666, 23.8)),
        (9.964, 0.76, None),
        (19.817, 1.7, (1.55332, 71.7)),  # 10
        (-40.328, d11, None),
        (-133.988, 1.8, (1.80518, 25.4)),
        (-24.167, 2.15, None),
        (-12.621, 1.1, (1.80139, 45.5)),
        (-70.306, d15, None),  # 15
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9097880B2/example-1")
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
