"""US8018660B2/example-2: zoom lens, 11 elements, 4.42 to 52.51 mm, f/2 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.42, 2.0, 26.96, 0.7, 16.94, 4.29, 6.45),
    2: (21.36, 2.76, 6.01, 15.25, 5.97, 2.12, 8.63),
    3: (52.51, 3.2, 2.45, 19.45, 2.63, 6.85, 3.9),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.241274, -3.87279e-04, -2.78067e-06, -1.05141e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (39.416, 1.0, (1.84666, 23.8)),  # 1
        (20.944, 4.18, (1.60311, 60.6)),
        (-9330.579, 0.18, None),
        (20.158, 2.83, (1.713, 53.9)),
        (57.829, d5, None),  # 5
        (38.906, 0.6, (1.883, 40.8)),
        (4.766, 2.15, None),
        (-18.473, 0.5, (1.86254, 41.4)),
        (16.399, 0.41, None),
        (10.453, 1.62, (1.92286, 18.9)),  # 10
        (215.693, d11, None),
        (7.572, 2.3, (1.58313, 59.4)),
        (-45.145, 1.0, None),
        (INF, 1.7, None),  # 14: stop
        (23.972, 0.5, (1.84666, 23.8)),  # 15
        (7.244, 0.8, None),
        (25.104, 1.3, (1.48749, 70.2)),
        (-24.604, d18, None),
        (11.22, 1.65, (1.883, 40.8)),
        (-31.419, 0.45, (2.14352, 17.8)),  # 20
        (-2058.495, d21, None),
        (INF, 1.5, (1.544, 60)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018660B2/example-2")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
