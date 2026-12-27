"""US8587876B2/example-7: zoom lens, 7 elements, 4.93 to 18.55 mm, f/3.5 to 6.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (4.93, 3.5, 44.535, 11.45, 1.58, 2.93),
    2: (9.99, 5.79, None, 4.47, 12.34, 1.66),
    3: (18.55, 6.99, None, 0.4, 24.08, 0.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.03975e-03, -3.13927e-05, 3.28916e-07),
    2: (4.165, 8.5877e-04, 1.54895e-05, -7.16243e-07),
    5: (0.0, -8.3356e-04, 2.40172e-05, 0.0),
    6: (0.0, -7.1544e-04, 1.68215e-05, 0.0),
    8: (0.0, -5.5147e-04, -6.20584e-07, 0.0),
    9: (0.0, 4.69307e-04, 0.0, 0.0),
    14: (0.0, 5.2002e-04, -2.65063e-06, 0.0),
    15: (0.0, -4.62715e-04, 5.83109e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-7.732, 0.97, (1.5311, 55.91)),  # 1
        (12.844, 1.86, None),
        (INF, 7.0, (1.883, 40.8)),
        (INF, 0.3, None),
        (-177.135, 1.5, (1.63493, 23.9)),  # 5
        (-23.553, d6, None),
        (INF, 0.7, None),  # 7: stop
        (6.1, 2.45, (1.58313, 59.46)),
        (-13.726, 0.1, None),
        (18.057, 3.22, (1.6779, 55.34)),  # 10
        (-17.834, 0.52, (1.8, 29.84)),
        (4.573, d12, None),
        (13.533, 3.35, (1.51633, 64.06)),
        (-9.332, d14, None),
        (-18.206, 0.61, (1.5311, 55.91)),  # 15
        (-18.631, 0.35, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8587876B2/example-7")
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
