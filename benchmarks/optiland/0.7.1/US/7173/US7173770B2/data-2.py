"""US7173770B2/data-2: zoom lens, 6 elements, 28.94 to 115.8 mm, f/6 to 13.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11, d13
    1: (28.94, 6.0, 37.5, 1.82, 2.65, 12.76, 8.446846),
    2: (57.95, 9.2, 20.3, 5.41, 3.44, 7.36, 30.549744),
    3: (115.8, 13.4, 10.5, 12.77, 4.22, 3.68, 65.235407),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -2.2952e-05, 4.9641e-07, 3.3577e-08, 9.34e-11),
    11: (0.0, 8.96e-05, 1.7434e-06, -2.0088e-08, 9.1843e-10),
    12: (0.0, 7.8974e-05, 3.6755e-07, -2.2277e-09, 1.9965e-11),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-18.426, 1.0, (1.6727, 32.1)),  # 1
        (-36.743, 0.2, None),
        (24.426, 2.46, (1.48749, 70.23)),
        (-30.5, d4, None),
        (INF, d5, None),  # 5: stop
        (-10.486, 1.0, (1.741, 52.64)),
        (-104.115, 0.2, None),
        (42.619, 3.0, (1.51742, 52.43)),
        (-17.557, 0.2, None),
        (127.054, 3.35, (1.58313, 59.46)),  # 10
        (-12.398, d11, None),
        (-13.042, 1.5, (1.7432, 49.34)),
        (177.614, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7173770B2/data-2")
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
