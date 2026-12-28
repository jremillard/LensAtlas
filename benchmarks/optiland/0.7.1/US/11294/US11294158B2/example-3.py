"""US11294158B2/example-3: zoom lens, 26 elements, 81.027 to 244.702 mm, f/2.76 to 3.3. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d23, d28, d34
    1: (81.027, 2.76, 16.1, 2.041, 32.862, 25.563, 16.013),
    2: (244.702, 3.3, 5.3, 62.993, 0.994, 6.072, 6.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.3978809e-08, 4.9176282e-12, -4.2033477e-15, 2.4438428e-18, -5.3226393e-22),
    14: (0.0, -7.6450943e-08, -9.4030701e-12, -8.2856022e-16, -1.1581302e-19, -1.488692e-22),
}  # fmt: skip


def rows(d15, d23, d28, d34):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (642.97278, 2.9, (1.48749, 70.24)),  # 1
        (93.11328, 1.1, None),
        (89.42162, 8.618, (1.84666, 23.88)),
        (212.86324, 7.091, None),
        (-371.53014, 2.5, (1.90265, 35.77)),  # 5
        (172.97633, 2.291, None),
        (187.10445, 11.13, (1.53775, 74.7)),
        (-182.41037, 0.12, None),
        (142.97249, 2.46, (1.80518, 25.46)),
        (108.1117, 21.798, None),  # 10
        (106.79782, 2.5, (1.84666, 23.8)),
        (75.61594, 13.388, (1.437, 95.1)),
        (-1018.59156, 0.12, None),
        (80.25963, 9.438, (1.53775, 74.7)),
        (402.48254, d15, None),  # 15
        (77.09641, 6.941, (1.738, 32.33)),
        (-107.5989, 0.91, (1.4139, 100.82)),
        (65.7372, 3.853, None),
        (-935.39394, 0.81, (1.804, 46.53)),
        (37.45461, 3.024, (1.80518, 25.46)),  # 20
        (59.64383, 6.305, None),
        (-51.07866, 1.0, (1.816, 46.62)),
        (192.32408, d23, None),
        (272.8566, 3.787, (1.8485, 43.79)),
        (-125.15392, 0.12, None),  # 25
        (420.8413, 4.795, (1.53775, 74.7)),
        (-81.43983, 1.31, (1.84661, 23.88)),
        (-283.65163, d28, None),
        (INF, 1.241, None),  # 29: stop
        (133.96017, 3.627, (1.56883, 56.04)),  # 30
        (-327.96392, 0.12, None),
        (60.05688, 9.224, (1.53775, 74.7)),
        (-59.02377, 0.8, (1.90043, 37.37)),
        (117.14418, d34, None),
        (60.86232, 1.2, (1.59349, 67)),  # 35
        (47.48298, 7.375, (1.5927, 35.31)),
        (-124.74716, 1.556, None),
        (47.0249, 6.555, (1.53775, 74.7)),
        (-790.46716, 0.7, (1.8707, 40.73)),
        (37.10259, 4.744, None),  # 40
        (622.15676, 3.905, (1.5186, 69.89)),
        (-67.8044, 23.148, None),
        (-34.20544, 0.81, (1.55032, 75.5)),
        (198.50236, 3.013, (1.84661, 23.88)),
        (-125.87949, 2.0, None),  # 45
        (INF, 2.62, (1.5168, 64.2)),
        (INF, 38.561, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11294158B2/example-3")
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
