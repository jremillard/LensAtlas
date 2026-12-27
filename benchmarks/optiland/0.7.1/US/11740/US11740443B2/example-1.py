"""US11740443B2/example-1: zoom lens, 33 elements, 8.291 to 1000.085 mm, f/1.76 to 5.17. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 36

POSITIONS = {  # focal length, F-number, d12, d23, d28, d35
    1: (8.291, 1.76, 2.723, 295.478, 2.496, 2.318),
    2: (179.225, 1.76, 160.691, 79.686, 12.006, 50.632),
    3: (1000.085, 5.17, 179.393, 2.937, 4.223, 116.462),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (0.0, 3.3484999e-07, 3.4708539e-07, 1.781564e-07, -4.5054058e-08, 6.7040497e-09, -5.9737791e-10, 3.4501013e-11, -1.7034215e-12, 9.6957627e-14, -4.4624137e-15, 8.3632689e-17, 2.0291266e-18, -1.181314e-19, 1.5090915e-21),
    25: (0.0, 1.4341034e-09, 1.0726671e-07, -5.45983e-09, 4.5446725e-10, -1.180822e-11, 7.9933403e-14, -9.1511307e-15, 3.7107919e-16, 5.5308506e-18, -2.9574739e-19, -2.3635232e-21, 1.2147121e-22, 3.7765063e-25, -1.9548099e-26),
    31: (0.0, -2.4837372e-09, -2.3796633e-07, -1.1625905e-08, 1.0618218e-09, -3.9021456e-11, 3.657903e-13, 2.2388337e-15, 2.8939265e-16, -5.6245445e-18, -1.6931128e-19, 2.243072e-21, 5.3204136e-23, -3.501078e-25, -6.9906878e-27),
}  # fmt: skip


def rows(d12, d23, d28, d35):
    """Surfaces 1 to 64: radius, thickness, (index, Abbe number)."""
    return [
        (-1314.44736, 4.4, (1.83481, 42.73)),  # 1
        (375.22212, 2.0, None),
        (380.98802, 24.22, (1.43387, 95.18)),
        (-619.18405, 0.12, None),
        (584.09992, 13.63, (1.43387, 95.18)),  # 5
        (-1937.22858, 21.52, None),
        (396.4376, 17.34, (1.43387, 95.18)),
        (-2314.51657, 0.12, None),
        (295.16013, 19.2, (1.437, 95.1)),
        (INF, 2.16, None),  # 10
        (172.64422, 16.94, (1.437, 95.1)),
        (358.69766, d12, None),
        (935.98696, 1.8, (1.90366, 31.31)),
        (50.73223, 6.01, None),
        (-135.10191, 1.8, (1.8707, 40.73)),  # 15
        (40.808, 4.96, (1.437, 95.1)),
        (150.59356, 4.69, None),
        (-53.0433, 1.8, (1.898, 34)),
        (136.794, 4.72, (1.89286, 20.36)),
        (-96.87418, 0.14, None),  # 20
        (440.21414, 9.39, (1.80518, 25.45)),
        (-34.56, 1.82, (1.804, 46.53)),
        (-572.90804, d23, None),
        (246.87583, 11.64, (1.497, 81.54)),
        (-123.60927, 0.12, None),  # 25
        (416.68258, 10.11, (1.437, 95.1)),
        (-127.844, 2.52, (1.5927, 35.27)),
        (-1862.36878, d28, None),
        (120.01989, 12.81, (1.437, 95.1)),
        (-225.91503, 0.12, None),  # 30
        (239.27475, 6.17, (1.437, 95.1)),
        (-432.65553, 0.23, None),
        (884.55488, 2.41, (1.85883, 30)),
        (162.556, 9.05, (1.437, 95.1)),
        (-316.4619, d35, None),  # 35
        (INF, 5.74, None),  # 36: stop
        (-109.60235, 1.3, (1.801, 34.97)),
        (82.2928, 0.12, None),
        (49.51289, 4.61, (1.84666, 23.78)),
        (354.30763, 0.86, None),  # 40
        (-531.15341, 1.3, (1.64, 60.08)),
        (82.11128, 9.77, None),
        (-446.16003, 2.45, (1.801, 34.97)),
        (49.371, 16.95, (1.80518, 25.43)),
        (-59.80055, 1.65, None),  # 45
        (-37.24, 1.8, (1.7725, 49.6)),
        (37.24, 8.7, (1.53172, 48.84)),
        (-74.93557, 0.12, None),
        (-195.94504, 3.16, (1.56732, 42.82)),
        (-78.4384, 8.51, None),  # 50
        (-59.29837, 4.28, (1.54814, 45.78)),
        (-33.89154, 0.58, None),
        (-925.12829, 9.19, (2.00069, 25.46)),
        (53.62076, 1.22, None),
        (40.81294, 11.26, (1.53172, 48.84)),  # 55
        (-40.81294, 0.12, None),
        (78.01863, 7.68, (1.59551, 39.24)),
        (-30.209, 2.1, (2.00069, 25.46)),
        (-150.40026, 0.25, None),
        (INF, 1.0, (1.51633, 64.14)),  # 60
        (INF, 11.372, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11740443B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 59, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[58:-1])
    )
print(json.dumps(out))
