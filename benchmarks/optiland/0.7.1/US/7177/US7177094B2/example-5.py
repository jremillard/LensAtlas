"""US7177094B2/example-5: zoom lens, 9 elements, 6.008 to 14.497 mm, f/2.85 to 4.37. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (6.00754, 2.8495, 32.6, 14.07403, 1.39969, 6.73599),
    2: (9.32975, 3.5727, 21.6, 7.43206, 9.03177, 5.75394),
    3: (14.49731, 4.37, 13.9, 1.49953, 6.40046, 14.3098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -6.0228e-04, -1.9006e-05, 4.0887e-07, -4.9789e-08),
    10: (0.0, -2.8288e-04, -4.3087e-06, -4.8342e-07, 0.0),
    15: (0.0, 1.4603e-05, -9.3569e-08, 2.0899e-07, 0.0),
    17: (0.0, -1.8274e-04, 1.4781e-06, -1.265e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (17.986, 1.2, (1.7859, 44.2)),  # 1
        (8.3182, 2.9, None),
        (INF, 12.5, (1.7859, 44.2)),
        (INF, 0.3, None),
        (72.7266, 0.9, (1.58313, 59.38)),  # 5
        (5.2266, 0.44, None),
        (7.1726, 1.9, (1.834, 37.16)),
        (22.4388, d8, None),
        (INF, 1.0, None),  # 9: stop
        (5.2528, 2.5, (1.7432, 49.34)),  # 10
        (10.0, 0.7, (1.84666, 23.78)),
        (4.6454, 0.8, None),
        (13.3752, 1.5, (1.72916, 54.68)),
        (-37.9999, d14, None),
        (10.5633, 1.4, (1.48749, 70.23)),  # 15
        (15.0339, d16, None),
        (38.6419, 2.1, (1.7432, 49.34)),
        (-11.0, 0.8, (1.84666, 23.78)),
        (-30.508, 0.66, None),
        (INF, 1.44, (1.54771, 62.84)),  # 20
        (INF, 0.8, None),
        (INF, 0.6, (1.51633, 64.14)),
        (INF, 1.3598, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7177094B2/example-5")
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
