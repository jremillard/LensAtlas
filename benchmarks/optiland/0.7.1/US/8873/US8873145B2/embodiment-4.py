"""US8873145B2/embodiment-4: zoom lens, 8 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (14.4899, 3.64031, 40.4773, 18.874, 2.7324, 4.692, 14.198085),
    2: (24.2335, 5.30492, None, 7.4771, 8.3624, 5.6216, 14.197556),
    3: (40.5295, 5.82497, None, 0.6582, 17.4448, 7.1489, 14.195905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.57427e-05, -1.32744e-07, 0.0, 0.0),
    2: (0.0, -6.15065e-05, 2.24315e-07, 0.0, 0.0),
    3: (0.0, -1.29488e-04, 5.28895e-08, 3.07124e-09, 1.95031e-11),
    4: (0.0, -1.30285e-04, -5.4878e-08, 0.0, 0.0),
    5: (0.0, -1.34224e-04, 1.50304e-07, 0.0, 0.0),
    6: (0.0, -3.11109e-05, 6.81604e-07, 8.18975e-09, -1.32095e-10),
    11: (0.0, 6.85977e-05, 2.88568e-06, 0.0, 0.0),
    12: (0.0, 1.52226e-04, 2.52703e-06, -4.0491e-08, -3.74572e-09),
    13: (0.0, 1.78019e-05, -1.0232e-06, 0.0, 0.0),
    14: (0.0, 3.38629e-05, -1.03637e-06, 0.0, 0.0),
    15: (0.0, -3.09714e-05, 4.70375e-07, -2.34372e-09, 6.26523e-12),
    16: (0.0, -2.82431e-05, 2.5379e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (1000.0, 0.9, (1.80139, 45.4)),  # 1
        (9.9965, 3.6058, None),
        (17.0719, 1.6622, (2.0196, 21.5)),
        (28.7649, d4, None),
        (17.2335, 1.9494, (1.694, 56.3)),  # 5
        (-35.3104, 1.0552, None),
        (INF, 3.1277, None),  # 7: stop
        (15.3201, 0.4, (1.8061, 33.3)),
        (6.7145, 3.0951, (1.497, 81.6)),
        (-12.0311, 0.5, None),  # 10
        (-54.882, 0.4, (1.54, 56)),
        (13.2688, d12, None),
        (-41.8457, 0.6, (1.854, 40.4)),
        (27.7295, d14, None),
        (48.9066, 3.6211, (1.88202, 37.2)),  # 15
        (-36.5074, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8873145B2/embodiment-4")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
