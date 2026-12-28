"""US9946054B2/example-8: zoom lens, 16 elements, 3.69 to 276.75 mm, f/3.3 to 6.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d15, d22, d25, d28, d30
    1: (3.69, 3.3, 38.45, 0.61, 43.09, 3.56, 2.45, 2.58, 8.37, 1.49),
    2: (31.99, 5.7, 6.91, 50.34, 3.89, 6.1, 13.73, 9.4, 13.29, 2.54),
    3: (276.75, 6.9, 0.8, 78.51, 0.62, 0.46, 20.59, 22.29, 2.61, 1.82),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -3.79769e-05, -2.23452e-06, -1.20963e-08),
    17: (0.0, 8.38291e-05, -3.00299e-06, 0.0),
}  # fmt: skip


def rows(d6, d14, d15, d22, d25, d28, d30):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (109.24, 1.5, (1.91082, 35.3)),  # 1
        (63.423, 0.95, None),
        (77.51, 4.2, (1.497, 81.5)),
        (-372.197, 0.05, None),
        (47.699, 4.95, (1.43875, 94.9)),  # 5
        (490.395, d6, None),
        (-481.139, 0.69, (1.83481, 42.7)),
        (9.025, 3.7, None),
        (-67.315, 0.55, (1.804, 46.6)),
        (89.965, 1.67, None),  # 10
        (-18.31, 0.55, (1.83481, 42.7)),
        (-77.206, 0.05, None),
        (36.67, 1.71, (1.95906, 17.5)),
        (-73.395, d14, None),
        (INF, d15, None),  # 15: stop
        (10.354, 2.76, (1.55332, 71.7)),
        (-540.608, 2.27, None),
        (29.469, 0.5, (1.7725, 49.6)),
        (9.977, 0.45, None),
        (12.5, 0.5, (1.80518, 25.4)),  # 20
        (9.075, 3.68, (1.497, 81.5)),
        (-20.052, d22, None),
        (-57.514, 0.35, (1.7725, 49.6)),
        (10.615, 1.25, (1.6727, 32.1)),
        (59.741, d25, None),  # 25
        (23.478, 2.8, (1.7432, 49.3)),
        (-17.217, 0.46, (1.95906, 17.5)),
        (-32.674, d28, None),
        (-33.0, 0.5, (1.51633, 64.1)),
        (-94.5, d30, None),  # 30
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9946054B2/example-8")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
