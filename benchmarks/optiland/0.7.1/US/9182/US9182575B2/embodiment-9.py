"""US9182575B2/embodiment-9: zoom lens, 9 elements, 4.55 to 21.507 mm, f/2.26 to 5.91. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (4.5498, 2.26419, 41.9033, 13.136, 3.5311, 3.555, 0.384463),
    2: (10.2364, 3.48945, None, 4.1603, 10.683, 3.1597, 0.364671),
    3: (21.5074, 5.90718, None, 0.3, 23.7691, 2.8168, 0.321988),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.78655e-04, 1.7885e-05, -3.97728e-07, -1.54273e-09, 1.76094e-10, -1.8717e-12, 0.0),
    2: (-3.7973, 3.0328e-03, -1.51755e-04, 1.07402e-05, -4.5107e-07, 8.93059e-09, -1.72068e-11, -1.39873e-12),
    5: (0.0, -5.25998e-04, -2.96663e-05, 4.2146e-07, 1.28255e-07, -2.65635e-08, 8.48687e-10, 0.0),
    14: (0.0, 6.43797e-04, -1.59684e-04, 1.78702e-05, -1.01388e-06, 2.02058e-08, 0.0, 0.0),
    15: (0.0, 1.00911e-03, -1.8149e-04, 1.93687e-05, -1.05735e-06, 2.05281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (1695.369, 0.1, (1.772, 50)),  # 1
        (5.0, 2.02, None),
        (8.67, 0.787, (1.99537, 20.7)),
        (14.488, d4, None),
        (4.692, 1.223, (1.80434, 40.8)),  # 5
        (19.359, 0.15, None),
        (6.133, 0.976, (1.72, 50.3)),
        (61.32, 0.01, (1.56732, 42.8)),
        (61.32, 0.3, (1.84666, 23.8)),
        (3.368, 0.798, None),  # 10
        (24.075, 0.558, (1.834, 37.3)),
        (-26.221, 0.488, None),
        (INF, d13, None),  # 13: stop
        (42.121, 1.014, (1.51835, 70.3)),
        (-14.33, d15, None),  # 15
        (25.046, 0.5, (1.5168, 64.2)),
        (43.184, 0.4, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9182575B2/embodiment-9")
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
