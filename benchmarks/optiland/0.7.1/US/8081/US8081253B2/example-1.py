"""US8081253B2/example-1: zoom lens, 7 elements, 4.75 to 16.62 mm, f/2.88 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (4.75, 2.88, 39.41, 13.33, 2.3, 3.58),
    2: (7.51, 3.53, None, 6.87, 4.92, 3.64),
    3: (16.62, 5.85, None, 1.2, 14.45, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.28825e-03, -2.87635e-05, 1.43822e-08, 5.28531e-09),
    2: (0.968, 7.51526e-04, 1.29461e-05, -2.77211e-06, -7.8886e-11),
    6: (-2.315, 6.32399e-04, -7.60844e-05, -1.44293e-05, -2.09939e-06),
    7: (0.0, -3.7145e-04, -1.28789e-05, -3.03992e-05, 0.0),
    14: (-3.36, -3.71759e-04, 4.76797e-06, -1.08593e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-31.515, 0.8, (1.8061, 40.92)),  # 1
        (7.0, 2.03, None),
        (9.346, 1.28, (1.92286, 18.9)),
        (16.817, d4, None),
        (INF, 0.5, None),  # 5: stop
        (4.597, 1.74, (1.58313, 59.38)),
        (-10.331, 0.1, None),
        (7.257, 1.06, (1.804, 46.57)),
        (13.104, 0.5, (1.80518, 25.42)),
        (3.117, d10, None),  # 10
        (-10.0, 0.8, (1.52542, 55.78)),
        (-15.879, 0.1, None),
        (-61.608, 1.61, (1.52542, 55.78)),
        (-7.052, d14, None),
        (INF, 0.5, (1.54771, 62.84)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8081253B2/example-1")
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
