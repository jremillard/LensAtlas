"""US11221463B2/example-8: zoom lens, 14 elements, 8.15 to 24.57 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d7, d11, d21
    1: (8.15, 4.08, 57.725, 24.47, 23.01, 1.0),
    2: (14.15, 4.08, None, 8.6, 10.12, 14.51),
    3: (24.57, 4.08, None, 1.0, 3.12, 36.43),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.15842e-05, -6.0187e-09, 2.26869e-15),
    4: (-0.82, -2.95216e-05, -6.2316e-08, -1.51016e-13),
    13: (0.0, -8.67423e-06, 3.68045e-08, -1.97992e-10),
    14: (0.0, 3.9311e-05, 3.52998e-08, -3.5165e-12),
    22: (0.0, -2.5e-05, -1.33516e-08, 0.0),
    23: (0.0, 2.12952e-05, -2.60853e-08, 0.0),
}  # fmt: skip


def rows(d7, d11, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (154.92, 2.4, (1.62041, 60.29)),  # 1
        (20.605, 5.0, None),
        (27.657, 2.5, (1.7432, 49.34)),
        (12.005, 11.13, None),
        (-31.084, 1.8, (1.437, 95.1)),  # 5
        (50.401, 2.93, (1.90043, 37.37)),
        (-171.106, d7, None),
        (32.943, 4.8, (1.51742, 52.43)),
        (-25.225, 0.79, (1.883, 40.76)),
        (-89.573, 3.3, (1.6727, 32.1)),  # 10
        (-72.117, d11, None),
        (INF, 1.3, None),  # 12: stop
        (16.258, 6.27, (1.497, 81.54)),
        (-355.891, 2.21, None),
        (1406.028, 1.88, (1.43875, 94.66)),  # 15
        (-46.077, 2.74, None),
        (362.878, 0.9, (1.8061, 40.92)),
        (11.398, 3.09, (1.497, 81.61)),
        (44.995, 0.74, None),
        (335.744, 2.31, (1.54072, 47.23)),  # 20
        (-35.214, d21, None),
        (127.093, 4.8, (1.4971, 81.56)),
        (-21.252, 1.0, None),
        (-107.974, 1.5, (2.001, 29.13)),
        (203.62, 14.56, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-8")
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
