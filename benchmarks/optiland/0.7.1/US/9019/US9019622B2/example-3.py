"""US9019622B2/example-3: zoom lens, 13 elements, 4.407 to 176.305 mm, f/2.93 to 5.98. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d24, d28
    1: (4.4075, 2.93426, 44.15413, 0.89998, 34.127, 7.83663, 4.72518, 0.530155),
    2: (15.7, 4.03058, None, 21.63034, 12.24012, 8.06163, 14.39121, 0.530265),
    3: (47.60001, 4.87426, None, 43.30567, 5.46236, 6.24145, 22.925, 0.530352),
    4: (176.30548, 5.98056, None, 57.97751, 1.85, 32.61629, 3.04552, 0.530429),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-0.9448, 3.82466e-05, 0.0),
    16: (0.0, 6.09831e-05, -3.71841e-07),
}  # fmt: skip


def rows(d5, d13, d21, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (76.3753, 1.8, (1.91082, 35.25)),  # 1
        (47.975, 6.0, (1.437, 95)),
        (-218.0715, 0.2, None),
        (42.9114, 3.8, (1.49782, 82.57)),
        (177.493, d5, None),  # 5
        (315.0519, 1.1, (1.90265, 35.73)),
        (8.6946, 4.4, None),
        (-31.8602, 0.9, (1.788, 47.35)),
        (31.3673, 0.2, None),
        (15.7719, 4.6, (1.80518, 25.45)),  # 10
        (-17.5294, 0.6, None),
        (-14.3291, 0.8, (1.7725, 49.62)),
        (107.8052, d13, None),
        (INF, 0.75, None),  # 14: stop
        (9.158, 2.4, (1.59201, 67.05)),  # 15
        (-37.0828, 0.2, None),
        (11.0772, 2.4, (1.49782, 82.57)),
        (-134.8964, 1.5, (1.834, 37.18)),
        (7.037, 1.0, None),
        (67.8174, 1.5, (1.49782, 82.57)),  # 20
        (-26.8569, d21, None),
        (15.2863, 1.8, (1.59319, 67.9)),
        (-297.4796, 0.8, (1.6727, 32.19)),
        (41.2256, d24, None),
        (INF, 0.21, (1.5168, 63.88)),  # 25
        (INF, 0.39, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9019622B2/example-3")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
