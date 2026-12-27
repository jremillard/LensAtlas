"""US8665532B2/embodiment-6: zoom lens, 11 elements, 5.174 to 38.986 mm, f/3.33 to 6.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1741, 3.33258, 39.6961, 0.3, 13.981, 5.5392, 2.5583, 0.590763),
    2: (14.2159, 4.48231, None, 7.1473, 4.6401, 8.3586, 5.2807, 0.572661),
    3: (38.9864, 6.12929, None, 14.5962, 0.4013, 17.0324, 3.465, 0.544231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.77604e-04, -2.20211e-06, 3.36483e-09, 0.0, 0.0),
    6: (0.0, 1.31794e-04, -6.16913e-06, 2.36041e-06, -1.29947e-07, 2.81369e-09),
    12: (0.0, -4.54176e-04, -1.76469e-05, 4.29393e-06, -3.41897e-07, 0.0),
    13: (0.0, 4.45972e-04, -3.07567e-06, 1.99978e-06, -1.30307e-07, 0.0),
    18: (0.0, -2.37774e-04, 1.14625e-05, -6.99293e-07, 2.36503e-08, -1.02186e-09),
    19: (0.0, -1.20609e-04, -1.09827e-06, 3.03996e-07, -3.01827e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (17.8352, 0.5, (1.92286, 20.9)),  # 1
        (11.7716, 0.01, (1.56732, 42.8)),
        (11.7716, 3.2132, (1.70154, 41.1)),
        (199.6983, d4, None),
        (199.4225, 0.3, (1.8047, 41)),  # 5
        (5.5661, 2.8128, None),
        (-13.7153, 0.4, (1.7725, 49.6)),
        (316.8819, 0.15, None),
        (15.1361, 0.9545, (1.94595, 18)),
        (157.5211, d10, None),  # 10
        (INF, 0.625, None),  # 11: stop
        (5.8979, 2.4382, (1.5441, 56.1)),
        (-12.1047, 0.15, None),
        (5.1434, 1.653, (1.6968, 55.5)),
        (-16.9717, 0.01, (1.56732, 42.8)),  # 15
        (-16.9717, 0.3, (1.90366, 31.3)),
        (3.7779, d17, None),
        (8.4524, 1.6188, (1.51443, 63.3)),
        (27.615, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665532B2/embodiment-6")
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
