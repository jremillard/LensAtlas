"""US12461348B2/example-1: zoom lens, 16 elements, 10.33 to 19.39 mm, f/4.08 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d27
    1: (10.33, 4.08, 61.36, 24.06, 3.18, 4.97, 3.36),
    2: (15.0, 4.08, 55.26, 9.31, 3.92, 4.23, 11.64),
    3: (19.39, 4.12, 48.13, 2.42, 3.78, 4.37, 19.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.59429e-06, -2.61399e-08, 5.21697e-11, -5.59197e-14, 3.27515e-17, -8.57311e-21),
    2: (-0.876022, 9.21103e-06, -3.58438e-08, -4.52147e-11, 2.92832e-13, -4.25258e-16, 2.03592e-19),
    20: (0.0, 2.45229e-05, -3.72036e-08, -1.088e-09, 1.0397e-11, -1.91023e-14, 0.0),
    26: (0.0, 1.66615e-04, -1.90317e-06, 1.2323e-08, -9.41453e-11, 4.39584e-13, 0.0),
    27: (0.0, 1.69532e-04, -1.38711e-06, 4.53596e-09, -6.87436e-12, 2.41668e-14, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (37.0, 3.0, (1.58313, 59.4)),  # 1
        (17.814, 12.2, None),
        (52.582, 1.23, (1.91082, 35.2)),
        (17.849, 5.54, None),
        (30.037, 1.15, (1.59282, 68.6)),  # 5
        (18.728, 9.86, None),
        (-28.561, 1.1, (1.43875, 94.7)),
        (33.065, 4.99, (1.883, 40.8)),
        (-88.917, d9, None),
        (INF, d10, None),  # 10: stop
        (76.538, 1.86, (1.72047, 34.7)),
        (-170.686, d12, None),
        (21.236, 0.69, (1.8081, 22.8)),
        (10.223, 4.67, (1.673, 38.3)),
        (101.506, 0.8, None),  # 15
        (-48.763, 0.55, (1.883, 40.8)),
        (13.497, 2.73, (1.92286, 20.9)),
        (39.963, 0.35, None),
        (19.54, 5.55, (1.497, 81.5)),
        (-31.043, 0.15, None),  # 20
        (18.566, 0.64, (2.0509, 26.9)),
        (11.089, 7.99, (1.497, 81.5)),
        (-43.632, 0.35, None),
        (22.204, 0.9, (1.883, 40.8)),
        (16.576, 5.56, None),  # 25
        (-26.667, 1.9, (1.854, 40.4)),
        (-55.445, d27, None),
        (-497.495, 7.36, (1.497, 81.5)),
        (-33.423, 12.13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461348B2/example-1")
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
