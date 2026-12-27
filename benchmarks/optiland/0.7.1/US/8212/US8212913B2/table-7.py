"""US8212913B2/table-7: zoom lens, 12 elements, 4.753 to 83.979 mm, f/2.92 to 5.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21
    1: (4.7527, 2.91865, 38.5658, 0.6, 29.4831, 6.5761, 4.8935),
    2: (33.0026, 3.30336, None, 24.4631, 3.3553, 3.4161, 11.287),
    3: (83.9794, 5.03762, None, 29.3748, 2.1, 23.0855, 2.0923),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.47919e-04, -1.10265e-05, 1.53573e-07, -1.01357e-09),
    9: (0.0, 3.35472e-04, -1.13508e-05, 1.6425e-07, -9.04682e-10),
    16: (0.0, -3.01134e-04, -1.93372e-06, -3.62595e-07, 8.10901e-09),
    19: (0.0, -2.32545e-05, 1.43861e-06, -1.82598e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (48.62133, 1.15, (1.84666, 23.8)),  # 1
        (30.94094, 4.7458, (1.497, 81.6)),
        (2563.71125, 0.15, None),
        (27.26452, 3.084, (1.74676, 49.5)),
        (59.74032, d5, None),  # 5
        (31.36034, 0.7, (2.0006, 25.5)),
        (7.63968, 4.3993, None),
        (-19.60369, 0.8, (1.725, 54)),
        (21.36682, 1.154, None),
        (17.76074, 2.3189, (1.92286, 20.9)),  # 10
        (-29.7135, 0.45, (1.8053, 41.1)),
        (131.71172, d12, None),
        (INF, 1.2, None),  # 13: stop
        (8.93187, 1.7941, (1.68441, 56)),
        (215.91767, 2.5429, None),  # 15
        (10.91837, 2.0416, (1.66942, 46.6)),
        (-8.73541, 0.5235, (1.72812, 29.5)),
        (7.07039, d18, None),
        (13.4297, 3.1933, (1.57066, 61.6)),
        (-15.40937, 0.45, (1.847, 23.8)),  # 20
        (-32.10015, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, 0.87, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8212913B2/table-7")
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
