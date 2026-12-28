"""US7006302B2/example-7: zoom lens, 8 elements, 39.3 to 145 mm, f/6.2 to 13.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (39.3, 6.2, 28.0, 5.0, 9.68, 8.53),
    2: (75.5, 9.1, 15.58, 11.3, 4.98, 24.65),
    3: (145.0, 13.45, 8.36, 17.23, 1.2, 51.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 3.38358e-04, 2.38063e-06, -4.04123e-08, 6.37361e-09),
    10: (0.0, 5.61368e-04, 6.64717e-06, -2.28781e-07, 1.53151e-08),
    13: (-3.341, -9.45199e-06, -1.85763e-06, 3.83692e-08, -8.96675e-11),
    14: (0.0, -1.2783e-04, -2.88552e-06, 2.81282e-08, -7.02507e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-18.48, 1.2, (1.84666, 23.78)),  # 1
        (-24.497, 0.2, None),
        (22.917, 4.04, (1.497, 81.54)),
        (-49.504, d4, None),
        (INF, 1.2, None),  # 5: stop
        (-23.414, 1.0, (1.8061, 40.92)),
        (7.144, 2.18, (1.62004, 36.26)),
        (-45.233, 0.5, None),
        (10.841, 2.5, (1.58313, 59.38)),
        (26.817, 1.52, None),  # 10
        (-42.009, 3.09, (1.54072, 47.23)),
        (-10.509, d12, None),
        (-23.667, 2.5, (1.52542, 55.78)),
        (-27.641, 2.5, None),
        (-10.189, 1.5, (1.788, 47.37)),  # 15
        (-167.91, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-7")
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
