"""US11209610B2/example-2: zoom lens, 20 elements, 102.07 to 195.46 mm, f/5.76 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18
    1: (102.07, 5.76, 14.6, 1.4, 22.9, 21.26),
    2: (153.1, 5.77, None, 19.68, 11.82, 14.06),
    3: (195.46, 5.75, None, 27.81, 2.36, 15.38),
}

ASPHERES = {  # surface: K, A4, A5, ... A18
    31: (1.8572951, -7.9585494e-06, -1.490783e-06, 4.2339317e-07, -2.7907051e-08, -6.5256123e-09, 8.8207849e-10, 5.2992577e-11, -1.2046097e-11, 5.9429815e-14, 6.2840752e-14, -1.8375504e-15, -1.1338095e-16, 4.839449e-18, -1.7307582e-20, 5.4215077e-22),
    32: (0.0, -2.2962691e-06, 3.7895292e-07, -1.4303984e-07, 4.1518367e-08, -3.05424e-09, -5.9220323e-10, 9.3418571e-11, 7.0556013e-13, -6.9115733e-13, 2.0418357e-14, 1.6275861e-15, -7.6808141e-17, 1.4659805e-19, -6.5322496e-21, 5.1939347e-22),
}  # fmt: skip


def rows(d5, d13, d18):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (206.0312, 1.73, (1.8044, 39.59)),  # 1
        (64.5418, 8.67, (1.48749, 70.24)),
        (-189.6014, 0.105, None),
        (52.3561, 7.1663, (1.43875, 94.66)),
        (438.6302, d5, None),  # 5
        (125.5321, 6.1, (1.834, 37.16)),
        (-52.4682, 1.313, (1.59551, 39.24)),
        (26.4816, 6.4133, None),
        (-101.6739, 1.1073, (1.48749, 70.24)),
        (32.6627, 3.3, (1.84666, 23.78)),  # 10
        (152.8027, 3.2, None),
        (-28.2007, 0.84, (1.56732, 42.82)),
        (-165.3877, d13, None),
        (-438.8117, 2.14, (1.92286, 18.9)),
        (-71.9223, 0.2022, None),  # 15
        (140.1901, 3.1125, (1.53996, 59.46)),
        (-66.1164, 1.0185, (1.95906, 17.47)),
        (-438.4278, d18, None),
        (INF, 0.2001, None),  # 19: stop
        (26.4673, 5.05, (1.43875, 94.66)),  # 20
        (87.9611, 0.65, None),
        (30.2652, 4.6599, (1.56883, 56.36)),
        (-94.3354, 0.94, (1.83481, 42.74)),
        (18.2307, 5.61, (1.48749, 70.24)),
        (-95.1005, 4.101, None),  # 25
        (438.9819, 4.2003, (1.64769, 33.79)),
        (-18.9242, 0.8558, (1.62041, 60.29)),
        (41.1289, 1.3425, None),
        (-96.4646, 0.63, (1.85026, 32.27)),
        (123.0729, 6.792, None),  # 30
        (39.6084, 7.2, (1.5176, 63.5)),
        (-41.255, 16.1428, None),
        (-23.4825, 1.0, (1.48749, 70.24)),
        (-48.5094, 58.9998, None),
        (INF, 3.2, (1.5168, 64.2)),  # 35
        (INF, 1.0187, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11209610B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 34, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[33:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
