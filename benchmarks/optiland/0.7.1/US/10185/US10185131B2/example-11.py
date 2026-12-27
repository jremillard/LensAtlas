"""US10185131B2/example-11: zoom lens, 9 elements, 12 to 45.6 mm, f/3.63 to 6.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (12.0, 3.63, 47.51, 23.62, 10.37, 1.37),
    2: (23.34, 5.0, None, 8.88, 10.64, 8.17),
    3: (45.6, 6.5, None, 2.0, 9.81, 23.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -8.08236e-06, 2.03954e-07, -1.46805e-10, 0.0),
    4: (0.0, 5.21886e-06, 2.45894e-07, 0.0, 0.0),
    7: (0.0, -3.82772e-05, 1.95822e-08, 0.0, 0.0),
    8: (0.0, 1.05719e-04, 1.08481e-06, 0.0, 0.0),
    13: (0.0, 5.43769e-06, 4.60911e-06, -2.76062e-07, 1.31726e-08),
    17: (0.0, 5.8255e-06, 2.39336e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (46.8, 0.5, (1.94595, 17.98)),  # 1
        (15.484, 6.59, None),
        (-70.372, 0.5, (1.8061, 40.92)),
        (21.155, 0.67, None),
        (19.609, 4.41, (1.94595, 17.98)),  # 5
        (421.341, d6, None),
        (8.308, 4.0, (1.497, 81.61)),
        (35.848, 0.5, None),
        (25.929, 2.12, (1.497, 81.61)),
        (-33.929, 0.5, (2.00069, 25.46)),  # 10
        (-83.621, 1.0, None),
        (INF, 1.32, None),  # 12: stop
        (258.544, 3.92, (1.58313, 59.38)),
        (-5.22, 0.5, (1.8061, 40.92)),
        (-23.925, d15, None),  # 15
        (-8.2, 0.5, (1.497, 81.61)),
        (-24.601, d17, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-11")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
