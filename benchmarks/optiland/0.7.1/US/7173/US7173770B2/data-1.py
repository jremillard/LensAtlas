"""US7173770B2/data-1: zoom lens, 6 elements, 28.94 to 115.8 mm, f/5.9 to 13.4. Optiland 0.7.1.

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
    1: (28.94, 5.9, 37.45, 2.34, 2.55, 12.54, 8.289877),
    2: (58.0, 9.1, 20.4, 5.86, 3.66, 7.08, 30.174685),
    3: (115.8, 13.4, 10.55, 12.29, 4.77, 3.45, 65.680753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 9.5186e-05, 5.5869e-07, -6.9259e-09, 1.2356e-10),
    12: (0.0, 1.0076e-04, 1.7893e-07, -7.6886e-10, 2.3066e-11),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-19.081, 1.0, (1.6727, 32.1)),  # 1
        (-38.04, 0.2, None),
        (23.222, 2.46, (1.48749, 70.23)),
        (-34.496, d4, None),
        (INF, d5, None),  # 5: stop
        (-10.58, 1.0, (1.72916, 54.68)),
        (-72.938, 0.23, None),
        (73.863, 2.81, (1.51823, 58.9)),
        (-15.671, 0.2, None),
        (116.92, 3.3, (1.58313, 59.46)),  # 10
        (-13.127, d11, None),
        (-12.183, 1.5, (1.6935, 53.18)),
        (175.199, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7173770B2/data-1")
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
