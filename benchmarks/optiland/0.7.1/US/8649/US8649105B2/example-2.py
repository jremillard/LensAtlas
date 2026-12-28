"""US8649105B2/example-2: zoom lens, 13 elements, 6.48 to 8.68 mm, f/3.48 to 4.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (6.48, 3.48, 29.07, 0.75, 10.82, 13.46, 2.52, 7.59, 8.8),
    2: (21.19, 4.99, 10.36, 7.57, 5.34, 2.63, 13.34, 5.77, 10.63),
    3: (61.49, 5.74, 3.61, 15.31, 0.79, 0.44, 15.54, 10.16, 6.24),
    4: (55.37, 5.51, 4.0, 14.87, 1.04, 0.43, 15.55, 8.26, 8.14),
    5: (8.68, 4.06, 24.05, 1.54, 9.79, 10.33, 5.65, 9.57, 6.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.128711, -1.40311e-05, -4.83079e-07, 0.0),
    16: (-0.609172, -3.96922e-05, 2.92135e-08, -1.13412e-09),
    17: (-0.689933, 2.56587e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (37.973, 1.2, (1.84666, 23.9)),  # 1
        (21.912, 3.75, (1.48749, 70.2)),
        (50000.0, 0.1, None),
        (21.042, 2.3, (1.6968, 55.5)),
        (97.541, d5, None),  # 5
        (569.747, 1.05, (1.85135, 40.1)),
        (7.49, 3.88, None),
        (-15.594, 0.6, (1.713, 53.9)),
        (39.087, 0.1, None),
        (20.359, 1.85, (1.94595, 18)),  # 10
        (-86.093, d11, None),
        (INF, 8.5, (1.834, 37.2)),
        (INF, 1.4, None),
        (-11.967, 0.6, (1.51633, 64.1)),
        (-18.11, d15, None),  # 15
        (9.944, 2.5, (1.55332, 71.7)),
        (-36.069, 1.5, None),
        (INF, 1.0, None),  # 18: stop
        (12.222, 0.6, (1.84666, 23.9)),
        (7.719, 1.3, None),  # 20
        (18.265, 2.1, (1.48749, 70.2)),
        (-12.411, 0.6, (1.7725, 49.6)),
        (-25.912, 0.3, None),
        (INF, d24, None),
        (-32.69, 0.7, (1.48749, 70.2)),  # 25
        (32.69, d26, None),
        (16.906, 2.0, (1.48749, 70.2)),
        (-38.134, d28, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649105B2/example-2")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
