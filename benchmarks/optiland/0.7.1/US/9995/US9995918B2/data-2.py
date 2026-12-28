"""US9995918B2/data-2: zoom lens, 14 elements, 56.8 to 241.2 mm, f/4.16 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d21, d25, d27
    1: (56.8, 4.16, 13.52, 5.41, 31.63, 19.88, 4.1, 9.3, 39.68),
    2: (133.0, 5.18, 5.86, 40.62, 14.21, 13.27, 3.27, 10.13, 63.72),
    3: (241.2, 5.88, 3.24, 60.36, 1.5, 12.89, 2.03, 11.37, 76.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.28852e-09, -7.18541e-10, -1.0393e-12, -2.52055e-16, 1.95339e-18),
    4: (0.0, 1.17029e-06, 1.30889e-10, -1.52389e-12, -1.90898e-15, 5.52736e-18),
    20: (0.0, -3.09458e-06, -2.96795e-10, -1.17099e-10, 2.33552e-13, 1.96595e-15),
    26: (0.0, 1.72262e-07, -5.38878e-09, 1.59563e-09, -1.50506e-11, 2.97817e-14),
    27: (0.0, 2.0819e-07, 7.77213e-09, 6.48847e-10, 1.17877e-12, -5.99422e-14),
}  # fmt: skip


def rows(d4, d9, d15, d21, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (47.111, 7.55, (1.48749, 70.2)),  # 1
        (-217.75, 0.2, None),
        (107.076, 2.5, (1.58306, 30.2)),
        (51.047, d4, None),
        (393.995, 1.0, (1.7495, 35.3)),  # 5
        (18.914, 2.6, (1.92286, 18.9)),
        (32.919, 3.06, None),
        (-30.459, 0.8, (1.58913, 61.1)),
        (-130.959, d9, None),
        (-1915.736, 2.54, (1.804, 46.6)),  # 10
        (-51.903, 0.2, None),
        (28.596, 4.8, (1.497, 81.5)),
        (-63.009, 1.0, (1.91082, 35.3)),
        (128.891, 4.14, None),
        (INF, d15, None),  # 15: stop
        (-125.242, 1.29, (1.8229, 25.7)),
        (42.902, 0.24, None),
        (56.91, 3.11, (1.72342, 38)),
        (-53.334, 0.68, None),
        (25.213, 2.98, (1.58313, 59.4)),  # 20
        (307.091, d21, None),
        (-204.121, 1.49, (1.84666, 23.8)),
        (-55.303, 2.0, None),
        (-71.071, 0.7, (1.804, 46.6)),
        (25.122, d25, None),  # 25
        (44.821, 2.09, (1.58306, 30.2)),
        (143.03, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9995918B2/data-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
