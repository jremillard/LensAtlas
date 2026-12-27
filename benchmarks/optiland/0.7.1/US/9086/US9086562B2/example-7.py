"""US9086562B2/example-7: zoom lens, 14 elements, 28.84 to 72.75 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, d5, d14, d24, d26, d28
    1: (28.84, 4.12, 1.0, 12.971, 7.503, 5.977, 25.912),
    2: (45.5, 4.12, 13.12, 5.879, 6.037, 7.443, 33.047),
    3: (72.75, 4.12, 22.636, 1.5, 2.0, 11.48, 47.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.097e-05, -5.1159e-08, 1.1353e-10, -2.0615e-13),
    13: (0.0, 1.5066e-05, 8.2319e-08, -6.0664e-10, 5.8657e-12),
    15: (0.0, -2.9241e-05, -1.4208e-07, 2.307e-09, -2.4702e-11),
    16: (0.0, -2.4753e-05, -9.9558e-08, 1.5608e-09, -1.9117e-11),
    23: (0.0, -2.6731e-05, 6.2249e-08, -4.1132e-10, 6.0578e-13),
    24: (0.0, 1.8488e-05, -8.6537e-10, -1.9515e-11, -6.41e-13),
    26: (0.0, -2.6862e-06, 1.5049e-09, 2.4153e-10, -1.2941e-12),
}  # fmt: skip


def rows(d5, d14, d24, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (41.282, 1.8, (1.85505, 23.78)),  # 1
        (32.676, 10.099, (1.59489, 68.62)),
        (74.923, 0.6, None),
        (60.278, 3.8, (1.6998, 55.46)),
        (119.305, d5, None),  # 5
        (99.412, 0.08, (1.5529, 45)),
        (87.483, 1.2, (1.7469, 49.22)),
        (12.076, 6.716, None),
        (-2366.58, 0.9, (1.80932, 39.64)),
        (55.943, 0.5, None),  # 10
        (34.051, 3.539, (1.85505, 23.78)),
        (-53.349, 0.471, None),
        (-31.279, 0.9, (1.81081, 40.73)),
        (-199.904, d14, None),
        (174.339, 2.356, (1.59412, 67.02)),  # 15
        (-34.914, 2.5, None),
        (INF, 1.5, None),  # 17: stop
        (16.764, 1.6, (1.59489, 68.62)),
        (24.52, 3.281, None),
        (-43.782, 0.8, (1.91048, 31.31)),  # 20
        (19.371, 2.988, (1.56605, 60.83)),
        (-341.217, 3.407, None),
        (33.14, 6.0, (1.6998, 55.46)),
        (-20.401, d24, None),
        (329.992, 0.8, (1.62518, 58.16)),  # 25
        (27.93, d26, None),
        (INF, 0.8, (1.51872, 64.2)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9086562B2/example-7")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
