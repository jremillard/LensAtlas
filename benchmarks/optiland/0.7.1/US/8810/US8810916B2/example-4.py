"""US8810916B2/example-4: zoom lens, 10 elements, 7.55 to 36.86 mm, f/4.14 to 6.24. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (7.55, 4.14, 39.405, 0.32, 5.67, 10.4, 0.63, 3.6),
    2: (17.41, 5.02, None, 5.58, 1.85, 5.55, 5.95, 1.69),
    3: (36.86, 6.24, None, 10.34, 0.53, 0.32, 7.75, 1.69),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.82437e-05, -3.38346e-08),
    10: (-0.984, -1.2993e-04, -7.2321e-06),
    12: (0.0, -2.15959e-04, 1.97863e-06),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (18.481, 0.69, (1.94595, 17.98)),  # 1
        (13.976, 1.87, (1.7432, 49.34)),
        (-141.589, d3, None),
        (-245.957, 0.63, (2.00272, 19.32)),
        (6.867, 1.63, None),  # 5
        (-14.601, 0.63, (1.79952, 42.22)),
        (5.055, 1.68, (1.94595, 17.98)),
        (43.922, d8, None),
        (INF, 0.63, None),  # 9: stop
        (20.812, 0.97, (1.62263, 58.16)),  # 10
        (-24.737, d11, None),
        (14.613, 2.93, (1.497, 81.54)),
        (-6.336, 1.38, (1.883, 40.76)),
        (-9.064, d14, None),
        (-1468.568, 0.63, (1.84666, 23.78)),  # 15
        (11.751, d16, None),
        (31.674, 1.92, (1.883, 40.76)),
        (-24.716, 15.62, None),
        (INF, 1.13, (1.51633, 64.14)),
        (INF, 1.18, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8810916B2/example-4")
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
