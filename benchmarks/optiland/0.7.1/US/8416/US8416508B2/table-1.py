"""US8416508B2/table-1: zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.6 to 6.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d13, d15, d19
    1: (3.7, 3.6, 46.7, 7.844, 1.925, 3.034, -0.002633),
    2: (6.2, 4.7, 26.8, 3.882, 5.235, 3.686, -0.004996),
    3: (10.5, 6.2, 15.5, 0.399, 1.511, 10.893, -0.008004),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.22e-04, 7.494e-04, -3.556e-05),
    6: (0.0, -8.9e-03, 1.065e-03, 1.783e-04),
    7: (0.0, -8.024e-03, -5.216e-05, 1.562e-04),
    8: (0.0, -6.41e-04, -3.196e-04, 0.0),
    10: (0.0, -2.452e-03, -1.878e-04, -4.828e-05),
    11: (0.0, 6.138e-03, -9.375e-04, 4.318e-05),
    12: (0.0, 1.29e-03, -9.876e-05, -1.281e-05),
    13: (0.0, -1.409e-04, 1.214e-03, -9.921e-05),
    14: (0.0, -1.135e-04, -1.085e-04, 1.058e-05),
    15: (0.0, -3.201e-04, -1.047e-04, 6.83e-06),
}  # fmt: skip


def rows(d8, d13, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (-98.451, 0.5, (1.8042, 46.5)),  # 1
        (5.41, 0.75, None),
        (INF, 4.27, (1.744, 44.9)),
        (INF, 0.1, None),
        (-161.191, 0.5, (1.54358, 55.7)),  # 5
        (4.317, 0.18, None),
        (4.266, 1.17, (1.60641, 27.2)),
        (29.231, d8, None),
        (INF, 0.0, None),  # 9: stop
        (3.644, 2.0, (1.4971, 81.6)),  # 10
        (-4.88, 0.68, None),
        (229.861, 0.6, (1.60641, 27.2)),
        (3.973, d13, None),
        (18.616, 1.04, (1.54358, 55.7)),
        (-48.041, d15, None),  # 15
        (INF, 4.0, (1.744, 44.9)),
        (INF, 0.2, None),
        (INF, 0.445, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8416508B2/table-1")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
