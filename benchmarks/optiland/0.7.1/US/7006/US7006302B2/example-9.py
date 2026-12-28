"""US7006302B2/example-9: zoom lens, 8 elements, 39.32 to 149.582 mm, f/6 to 13. Optiland 0.7.1.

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
    1: (39.32, 6.0, 28.11, 4.38, 10.19, 8.39),
    2: (75.541, 9.0, 15.65, 12.58, 5.13, 23.17),
    3: (149.582, 13.0, 8.11, 17.59, 1.5, 52.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.16096e-04, 4.3989e-06, 0.0, 0.0),
    12: (0.0, -5.32787e-06, 4.60212e-06, -1.77226e-07, 5.08633e-09),
    13: (0.0, -9.17149e-05, -1.89922e-06, 4.63745e-08, -3.42772e-10),
    14: (0.0, -2.22227e-04, -3.89612e-06, 5.86071e-08, -4.01718e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-22.189, 1.21, (1.84666, 23.78)),  # 1
        (-28.872, 0.2, None),
        (19.699, 3.46, (1.497, 81.54)),
        (-162.696, d4, None),
        (INF, 1.13, None),  # 5: stop
        (-40.586, 1.03, (1.84666, 23.78)),
        (404.938, 0.87, None),
        (24.288, 3.48, (1.61293, 37)),
        (-5.886, 1.05, (1.788, 47.37)),
        (19.197, 0.34, None),  # 10
        (19.093, 4.03, (1.58313, 59.38)),
        (-9.247, d12, None),
        (-55.427, 3.31, (1.52542, 55.78)),
        (-88.668, 1.98, None),
        (-10.996, 1.5, (1.741, 52.64)),  # 15
        (174.539, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-9")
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
