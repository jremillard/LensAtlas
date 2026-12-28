"""US8953251B2/example-4: zoom lens, 12 elements, 5.16 to 74.61 mm, f/3.54 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d25
    1: (5.16, 3.54, 33.14, 0.51, 5.19, 19.83, 10.82, 3.58),
    2: (12.65, 4.63, 17.03, 4.88, 2.55, 7.81, 16.16, 10.25),
    3: (74.61, 5.77, 2.97, 16.89, 0.73, 1.04, 29.23, 3.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.237193, -1.02322e-04, -1.87083e-06, 1.29457e-08, -1.54018e-09),
    14: (0.171627, -1.86911e-04, 1.30969e-06, -3.87465e-07, 2.76372e-08),
    15: (0.0, -1.36039e-05, 2.90982e-06, -4.01768e-07, 3.38589e-08),
    19: (165.06, 5.45353e-05, 2.68368e-06, -1.59015e-07, 1.74965e-08),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (46.833, 0.88, (1.84666, 23.9)),  # 1
        (19.904, 4.38, (1.48749, 70.2)),
        (-374.792, 0.06, None),
        (21.129, 2.63, (1.83481, 42.7)),
        (128.748, d5, None),  # 5
        (346.613, 0.88, (1.85135, 40.1)),
        (6.613, 3.38, None),
        (-14.185, 0.5, (1.883, 40.8)),
        (17.357, 0.19, None),
        (14.353, 2.0, (1.95906, 17.5)),  # 10
        (-72.939, d11, None),
        (INF, 9.0, (1.834, 37.2)),
        (INF, d13, None),
        (9.136, 2.13, (1.55332, 71.7)),
        (-58.793, 1.0, None),  # 15
        (INF, 1.25, None),  # 16: stop
        (8.992, 0.63, (1.90366, 31.3)),
        (6.67, 1.75, None),
        (92.448, 3.25, (1.58313, 59.4)),
        (-7.058, 0.5, (1.834, 37.2)),  # 20
        (-20.616, 0.75, None),
        (INF, d22, None),
        (11.299, 0.63, (1.7725, 49.6)),
        (8.39, 2.63, (1.48749, 70.2)),
        (59.941, d25, None),  # 25
        (INF, 0.38, (1.51633, 64.1)),
        (INF, 1.63, None),
        (INF, 0.63, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8953251B2/example-4")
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
