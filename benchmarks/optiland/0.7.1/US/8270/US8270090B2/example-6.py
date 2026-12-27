"""US8270090B2/example-6: zoom lens, 12 elements, 5.05 to 17.42 mm, f/3.53 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18, d21, d23
    1: (5.05, 3.53, 40.43, 0.6, 9.58, 6.64, 1.51, 0.94, 4.64),
    2: (9.4, 4.39, None, 6.13, 4.05, 4.46, 3.7, 1.97, 3.61),
    3: (17.42, 5.08, None, 9.68, 0.5, 2.05, 6.11, 1.79, 3.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.24386e-04, 1.66671e-06, -6.40254e-08, 1.62666e-09),
    6: (0.0, 2.60978e-04, -4.24262e-06, 0.0, 0.0),
    7: (0.0, -3.0365e-05, 1.069e-06, -5.05687e-08, 1.47006e-09),
    13: (0.0, -1.27245e-04, -9.38995e-05, 1.49223e-05, -8.01384e-07),
    14: (0.0, 9.82059e-05, -9.56113e-05, 1.58272e-05, -8.74864e-07),
    16: (0.0, -4.01115e-04, -1.3816e-05, 1.68533e-06, -7.43591e-08),
}  # fmt: skip


def rows(d7, d12, d15, d18, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (44.538, 0.8, (2.00069, 25.46)),  # 1
        (9.675, 2.17, None),
        (INF, 8.1, (2.00069, 25.46)),
        (INF, 0.2, None),
        (14.485, 0.5, (1.68893, 31.16)),  # 5
        (17.071, 2.71, (1.76802, 49.24)),
        (-21.915, d7, None),
        (60.506, 0.5, (1.883, 40.76)),
        (7.091, 1.08, None),
        (-12.709, 0.45, (1.883, 40.76)),  # 10
        (8.208, 1.1, (1.92286, 20.88)),
        (-8266.919, d12, None),
        (9.985, 1.53, (1.61881, 63.85)),
        (-29.655, 1.0, None),
        (INF, d15, None),  # 15: stop
        (9.162, 2.39, (1.62299, 58.12)),
        (-7.357, 0.54, (1.92286, 20.88)),
        (-11.572, d18, None),
        (-93.671, 0.5, (2.0033, 28.27)),
        (4.419, 2.12, (1.51633, 64.14)),  # 20
        (10.777, d21, None),
        (13.729, 1.82, (1.84666, 23.78)),
        (-631.985, d23, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8270090B2/example-6")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
