"""US8526116B2/example-15: zoom lens, 13 elements, 5.05 to 48.54 mm, f/3.95 to 7.04. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d15, d21, d24
    1: (5.05, 3.95, 38.915, 0.37, 13.46, 11.02, 3.64, 1.56),
    2: (14.0, 4.29, None, 6.66, 7.17, 5.82, 5.58, 4.82),
    3: (48.54, 7.04, None, 13.3, 0.51, 0.48, 9.69, 6.06),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.24832e-05, 6.31971e-08, -8.27908e-09),
    6: (0.0, -1.09287e-04, -2.35334e-08, -4.30611e-09),
    7: (0.0, 3.4623e-05, 4.65553e-07, -1.01576e-10),
    8: (0.0, 1.58583e-04, 1.64633e-08, -5.91667e-09),
    9: (0.0, -3.66388e-05, -5.04628e-07, -1.15637e-07),
    10: (0.0, 2.95952e-05, 2.25204e-07, -7.86366e-09),
    16: (0.0, -1.64568e-04, -1.05784e-06, -2.51354e-08),
    17: (0.0, 1.36188e-04, -5.89279e-07, 2.03536e-08),
    25: (0.0, 3.05336e-04, -1.69536e-06, 1.36858e-07),
    26: (0.0, 4.24812e-04, -3.79914e-06, 2.10868e-07),
}  # fmt: skip


def rows(d8, d14, d15, d21, d24):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (-129.166, 0.5, (1.91082, 35.25)),  # 1
        (18.296, 1.47, None),
        (INF, 13.0, (2.001, 29.14)),
        (INF, 0.2, None),
        (65.65, 2.11, (1.4971, 81.56)),  # 5
        (-21.117, 0.2, None),
        (13.823, 1.85, (1.55332, 71.68)),
        (5692.2, d8, None),
        (-907.669, 0.4, (1.85135, 40.1)),
        (8.467, 1.62, None),  # 10
        (-9.091, 0.39, (1.59282, 68.63)),
        (30.439, 0.2, None),
        (20.306, 1.56, (1.92286, 20.88)),
        (-48.932, d14, None),
        (INF, d15, None),  # 15: stop
        (6.534, 2.69, (1.58313, 59.38)),
        (-25.694, 0.2, None),
        (9.329, 2.44, (1.59551, 39.24)),
        (-8.081, 0.4, (1.91082, 35.25)),
        (4.135, 2.13, (1.497, 81.54)),  # 20
        (-21.153, d21, None),
        (23.639, 1.4, (1.64769, 33.79)),
        (-7.477, 0.43, (1.883, 40.76)),
        (5.877, d24, None),
        (18.883, 2.43, (1.53172, 48.84)),  # 25
        (-9.202, 2.37, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8526116B2/example-15")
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
