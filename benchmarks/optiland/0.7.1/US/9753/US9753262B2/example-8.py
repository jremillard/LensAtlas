"""US9753262B2/example-8: zoom lens, 15 elements, 12.84 to 60.72 mm, f/2.06 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d23, d27, d29
    1: (12.84, 2.06, 35.53, 0.97, 22.7, 1.79, 1.0, 1.6, 4.51, 2.43),
    2: (22.9, 3.5, 24.55, 7.15, 10.6, 2.24, 1.54, 3.01, 4.62, 7.31),
    3: (60.72, 4.0, 10.5, 20.08, 0.37, 1.49, 4.01, 4.89, 15.16, 8.21),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.373281, -2.87469e-05, -1.43879e-09, 0.0),
    12: (0.0, -7.10544e-06, 7.21597e-08, 0.0),
    17: (0.0, 5.01704e-06, 5.36124e-07, 9.06625e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    26: (0.0, 2.29362e-05, 1.01746e-06, -1.39431e-08),
    27: (0.0, 5.25145e-05, 5.24511e-07, -8.63217e-09),
}  # fmt: skip


def rows(d3, d9, d16, d21, d23, d27, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (42.934, 1.1, (1.92286, 18.9)),  # 1
        (32.95, 4.75, (1.7725, 49.6)),
        (580.069, d3, None),
        (-513.829, 0.75, (1.91082, 35.3)),
        (13.265, 5.83, None),  # 5
        (-29.292, 0.62, (1.713, 53.9)),
        (64.06, 0.06, None),
        (38.538, 2.2, (1.95906, 17.5)),
        (-161.691, d9, None),
        (INF, -0.1, None),  # 10
        (19.565, 3.4, (1.76802, 49.2)),
        (-158.134, 0.1, None),
        (11.551, 3.15, (1.48749, 70.2)),
        (19.661, 0.55, (2.00069, 25.5)),
        (10.935, 5.29, None),  # 15
        (INF, d16, None),  # 16: stop
        (16.975, 2.1, (1.6935, 53.2)),
        (137.85, 0.89, None),
        (-172.312, 0.65, (1.8165, 24.2)),
        (45.566, 3.05, (1.48749, 70.2)),  # 20
        (-17.026, d21, None),
        (-23.91, 0.5, (1.65503, 31)),
        (-60.232, d23, None),
        (145.122, 1.41, (1.97421, 19.8)),
        (518.995, 1.13, None),  # 25
        (-24.712, 0.7, (1.85135, 40.1)),
        (75.92, d27, None),
        (26.187, 3.5, (1.91082, 35.3)),
        (200.0, d29, None),
        (INF, 1.55, (1.51633, 64.1)),  # 30
        (INF, 3.31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9753262B2/example-8")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
