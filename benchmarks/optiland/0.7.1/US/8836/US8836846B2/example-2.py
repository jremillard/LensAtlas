"""US8836846B2/example-2: zoom lens, 8 elements, 16.36 to 48.55 mm, f/3.52 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d4, d12, d14, d16
    1: (16.36, 3.52, 23.622, 1.5, 2.699, 17.873068),
    2: (26.0, 4.42, 10.924, 2.873, 5.047, 20.438984),
    3: (48.55, 5.67, 1.5, 4.306, 6.838, 32.589596),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8981, 3.36674e-05, -4.49798e-09, 4.73252e-10, -1.86737e-12),
    5: (0.0, 8.93507e-06, 8.16036e-07, -1.8084e-08, 4.73973e-10),
    6: (0.0, 1.30834e-05, 1.04173e-06, -1.69999e-08, 4.52128e-10),
    11: (0.0, -1.81236e-04, 2.25394e-06, -2.21213e-08, 2.75285e-09),
    12: (0.0, 1.68672e-05, 3.00885e-06, -3.90391e-08, 3.46239e-09),
    13: (0.0, -4.80339e-04, 1.48179e-05, -2.16127e-07, -4.07265e-10),
    14: (0.0, -4.97887e-04, 1.55098e-05, -3.85762e-07, 3.09277e-09),
    15: (0.0, 3.66421e-05, 4.5036e-07, -1.14419e-08, 1.06259e-10),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-530.812, 1.5, (1.881, 40.14)),  # 1
        (13.312, 3.75, None),
        (19.154, 2.064, (2.00272, 19.32)),
        (31.732, d4, None),
        (12.823, 2.823, (1.59201, 67.02)),  # 5
        (139.378, 1.2, None),
        (INF, 0.3, None),  # 7: stop
        (9.526, 3.429, (1.497, 81.61)),
        (-28.022, 0.7, (1.83481, 42.72)),
        (8.958, 1.333, None),  # 10
        (10.967, 2.944, (1.55332, 71.68)),
        (-19.52, d12, None),
        (30.112, 0.8, (1.6935, 53.2)),
        (9.588, d14, None),
        (103.613, 1.5, (1.82115, 24.06)),  # 15
        (11462.532, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8836846B2/example-2")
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
