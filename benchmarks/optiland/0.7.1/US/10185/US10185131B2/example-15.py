"""US10185131B2/example-15: zoom lens, 9 elements, 10.4 to 19.97 mm, f/3.63 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (10.4, 3.63, 51.28, 15.97, 6.1, 5.0),
    2: (14.41, 4.6, None, 8.78, 6.11, 7.98),
    3: (19.97, 5.78, None, 4.11, 5.57, 13.02),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.44621e-06, -1.89593e-07, 1.96871e-09, 0.0),
    4: (0.0, -4.39405e-05, -6.05933e-07, 0.0, 0.0),
    8: (0.0, -5.08335e-05, 4.14805e-07, 0.0, 0.0),
    9: (0.0, 1.45376e-04, 8.8636e-07, 0.0, 0.0),
    13: (0.0, -1.78063e-04, -6.27491e-06, 1.47009e-07, -1.15453e-08),
    17: (0.0, 1.3508e-04, -1.07155e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (23.611, 0.5, (1.94595, 17.98)),  # 1
        (11.574, 4.83, None),
        (189.552, 0.5, (1.8061, 40.92)),
        (10.901, 1.82, None),
        (14.723, 4.0, (1.94595, 17.98)),  # 5
        (71.447, d6, None),
        (INF, 1.2, None),  # 7: stop
        (7.944, 2.35, (1.497, 81.61)),
        (117.82, 2.18, None),
        (12.682, 1.8, (1.497, 81.61)),  # 10
        (55.197, 0.5, (2.00069, 25.46)),
        (13.136, 1.0, None),
        (24.004, 3.14, (1.58313, 59.38)),
        (-7.794, 0.5, (1.8061, 40.92)),
        (-14.875, d15, None),  # 15
        (-8.2, 0.5, (1.497, 81.61)),
        (-28.497, d17, None),
        (INF, 2.6, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-15")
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
