"""US9154705B2/example-3: zoom lens, 18 elements, 4.76 to 95.55 mm, f/3.47 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27, d29
    1: (4.76, 3.47, 41.335, 0.8, 41.84, 4.22, 3.19, 5.23),
    2: (35.08, 5.54, None, 41.95, 13.67, 15.91, 7.71, 3.38),
    3: (260.91, 6.62, None, 69.3, 1.6, 13.77, 18.15, 1.8),
    4: (12.88, 4.17, None, 21.59, 23.63, 8.81, 6.7, 4.38),
    5: (95.55, 5.87, None, 59.66, 8.35, 19.93, 8.57, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.35873e-04, 8.58928e-07, 3.21007e-09),
    10: (0.0, -1.53459e-04, 1.33857e-06, 0.0),
    16: (0.0, -1.41136e-04, -9.04879e-07, -1.99592e-08),
    17: (0.0, 6.94959e-05, -3.89422e-07, 0.0),
    28: (0.0, 4.58752e-05, -7.85596e-06, 2.10231e-07),
    29: (0.0, 3.21304e-04, -1.27334e-05, 2.94771e-07),
}  # fmt: skip


def rows(d6, d14, d23, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (120.031, 1.4, (1.83481, 42.73)),  # 1
        (46.922, 0.01, (1.56384, 60.67)),
        (46.922, 6.65, (1.497, 81.54)),
        (-329.605, 0.25, None),
        (44.839, 5.5, (1.497, 81.54)),  # 5
        (380.838, d6, None),
        (139.069, 0.8, (1.883, 40.76)),
        (9.506, 4.97, None),
        (-20.883, 0.9, (1.74156, 49.21)),
        (93.656, 0.15, None),  # 10
        (35.537, 2.73, (1.92286, 18.9)),
        (-35.537, 0.01, (1.56384, 60.67)),
        (-35.537, 0.75, (1.83481, 42.73)),
        (INF, d14, None),
        (INF, 0.3, None),  # 15: stop
        (8.77, 3.1, (1.58233, 59.3)),
        (-32.598, 0.6, None),
        (11.5, 1.83, (1.53996, 59.46)),
        (64.409, 0.01, (1.56384, 60.67)),
        (64.409, 0.5, (1.90366, 31.32)),  # 20
        (7.0, 1.52, None),
        (14.664, 1.93, (1.497, 81.54)),
        (-545.11, d23, None),
        (-42.891, 0.6, (1.58313, 59.38)),
        (13.404, 0.01, (1.56384, 60.67)),  # 25
        (13.404, 1.06, (1.64769, 33.79)),
        (15.184, d27, None),
        (17.5, 2.9, (1.53071, 55.69)),
        (-16.424, d29, None),
        (INF, 0.3, (1.51633, 64.14)),  # 30
        (INF, 0.53, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9154705B2/example-3")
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
