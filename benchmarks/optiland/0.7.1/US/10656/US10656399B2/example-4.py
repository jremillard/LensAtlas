"""US10656399B2/example-4: zoom lens, 21 elements, 4.85 to 173.44 mm, f/1.63 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d10, d18, d26, d31
    1: (4.85, 1.63, 33.825, 0.6, 50.04, 19.82, 5.81),
    2: (28.43, 2.87, None, 34.01, 16.63, 8.86, 16.78),
    3: (173.44, 4.0, None, 49.49, 1.15, 22.11, 3.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 3.73016e-05, -2.44611e-07, 1.05667e-09),
    20: (0.0, -5.41756e-06, -2.01787e-09, 0.0),
    21: (0.0, 3.81261e-05, 3.24222e-08, 0.0),
}  # fmt: skip


def rows(d10, d18, d26, d31):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (303.491, 1.46, (1.7725, 49.6)),  # 1
        (68.178, 11.95, (1.43875, 94.93)),
        (-120.201, 0.2, None),
        (-412.807, 1.0, (1.734, 51.47)),
        (64.262, 8.54, (1.43875, 94.93)),  # 5
        (-183.839, 0.1, None),
        (60.295, 7.61, (1.43875, 94.93)),
        (-221.602, 0.1, None),
        (46.329, 6.34, (1.72916, 54.68)),
        (87.257, d10, None),  # 10
        (130.5, 1.1, (1.80139, 45.45)),
        (9.885, 4.59, None),
        (-12.135, 0.52, (1.72916, 54.68)),
        (-197.219, 0.2, None),
        (53.722, 2.4, (1.92119, 23.96)),  # 15
        (-25.559, 0.82, None),
        (-15.814, 0.5, (1.43875, 94.93)),
        (1866.84, d18, None),
        (INF, 1.1, None),  # 19: stop
        (27.319, 5.0, (1.497, 81.54)),  # 20
        (-79.395, 1.41, None),
        (60.427, 0.7, (1.7725, 49.6)),
        (41.717, 4.3, (1.43875, 94.93)),
        (-23.433, 0.2, None),
        (-208.826, 0.6, (1.72916, 54.68)),  # 25
        (31.122, d26, None),
        (30.089, 3.5, (1.43875, 94.93)),
        (-28.858, 0.1, None),
        (21.149, 3.15, (1.43875, 94.93)),
        (-37.098, 0.6, (1.8044, 39.59)),  # 30
        (120.0, d31, None),
        (31.728, 0.7, (1.816, 46.62)),
        (7.957, 3.39, (1.53172, 48.84)),
        (-114.251, 0.8, None),
        (13.892, 0.8, (1.72916, 54.68)),  # 35
        (7.0, 2.5, (1.43875, 94.93)),
        (76.08, 4.45, None),
        (INF, 2.12, (1.51633, 64.14)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10656399B2/example-4")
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
