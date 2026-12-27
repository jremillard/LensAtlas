"""US9154705B2/example-5: zoom lens, 16 elements, 4.75 to 95.55 mm, f/3.43 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d25, d27
    1: (4.75, 3.43, 41.335, 0.8, 41.85, 3.78, 4.03, 5.77),
    2: (35.08, 5.08, None, 43.57, 13.69, 15.78, 7.41, 3.81),
    3: (262.81, 6.63, None, 69.73, 1.6, 13.55, 19.25, 1.45),
    4: (12.88, 3.96, None, 21.66, 23.53, 8.4, 7.72, 4.98),
    5: (95.55, 5.71, None, 60.55, 8.57, 19.23, 9.21, 1.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.18299e-04, 6.14332e-07, 3.18339e-09, -1.35221e-11),
    10: (0.0, -1.38e-04, 1.09702e-06, 0.0, 0.0),
    16: (0.0, -1.34805e-04, -1.04724e-06, -1.69878e-08, 0.0),
    17: (0.0, 6.91534e-05, -6.60048e-07, 3.74372e-09, 0.0),
    26: (0.0, 5.10852e-05, -5.9663e-06, 1.8624e-07, 0.0),
    27: (0.0, 2.84587e-04, -1.20457e-05, 3.77138e-07, -2.2855e-09),
}  # fmt: skip


def rows(d6, d14, d23, d25, d27):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (123.235, 1.4, (1.83481, 42.73)),  # 1
        (47.421, 0.01, (1.56384, 60.67)),
        (47.421, 6.7, (1.497, 81.54)),
        (-300.81, 0.25, None),
        (44.865, 5.4, (1.497, 81.54)),  # 5
        (354.346, d6, None),
        (124.378, 0.8, (1.883, 40.76)),
        (9.549, 5.04, None),
        (-21.082, 0.9, (1.74156, 49.21)),
        (85.0, 0.15, None),  # 10
        (35.203, 2.74, (1.92286, 18.9)),
        (-35.203, 0.01, (1.56384, 60.67)),
        (-35.203, 0.7, (1.83481, 42.73)),
        (INF, d14, None),
        (INF, 0.3, None),  # 15: stop
        (8.88, 3.19, (1.58233, 59.3)),
        (-30.463, 0.6, None),
        (12.311, 2.03, (1.57099, 50.8)),
        (-309.773, 0.01, (1.56384, 60.67)),
        (-309.773, 0.5, (1.90366, 31.32)),  # 20
        (7.154, 1.41, None),
        (13.88, 1.94, (1.497, 81.54)),
        (-249.208, d23, None),
        (-33.528, 0.55, (1.48749, 70.23)),
        (14.44, d25, None),  # 25
        (17.5, 2.9, (1.53071, 55.69)),
        (-17.747, d27, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.53, None),
        (INF, 0.5, (1.51633, 64.14)),  # 30
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9154705B2/example-5")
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
