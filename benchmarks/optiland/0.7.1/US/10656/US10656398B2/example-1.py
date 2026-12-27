"""US10656398B2/example-1: zoom lens, 15 elements, 12.25 to 98.042 mm, f/4.08 to 4.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d15, d16, d23, d26
    1: (12.25, 4.082, 0.641, 19.976, 9.84, 1.993, 4.745),
    2: (34.428, 4.07, 20.611, 6.65, 5.993, 8.426, 15.485),
    3: (98.042, 4.053, 46.138, 1.513, 1.532, 16.174, 17.335),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.5765e-06, 2.0798e-07, -8.1344e-10, 1.2111e-12),
    7: (0.0, -3.9505e-05, 2.7652e-07, -1.5931e-09, 2.8563e-11),
    12: (0.0, -1.3529e-05, 3.9708e-07, 6.2625e-10, -1.5563e-11),
    13: (0.0, -1.4948e-05, 4.4034e-07, -2.8038e-09, 3.4123e-13),
    17: (0.0, -3.1826e-05, 9.3015e-09, 2.7312e-10, -2.3047e-12),
    18: (0.0, 3.73e-05, -1.2953e-08, 5.8604e-10, -2.3311e-12),
    27: (0.0, 2.232e-05, 1.2133e-08, -2.442e-10, 1.329e-13),
    28: (0.0, 3.2583e-05, -3.6593e-08, -1.9488e-10, 0.0),
}  # fmt: skip


def rows(d5, d15, d16, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (57.514, 1.4, (1.90366, 31.32)),  # 1
        (43.202, 7.5, (1.497, 81.61)),
        (344.317, 0.2, None),
        (63.135, 4.2, (1.497, 81.61)),
        (222.298, d5, None),  # 5
        (468.367, 1.2, (1.80139, 45.45)),
        (13.283, 5.632, None),
        (-43.235, 1.218, (1.804, 46.58)),
        (94.296, 0.15, None),
        (105.915, 2.674, (1.85478, 24.8)),  # 10
        (-37.594, 2.241, None),
        (-14.22, 0.9, (1.497, 81.61)),
        (1214.972, 0.1, None),
        (78.971, 2.2, (1.8, 29.84)),
        (-105.866, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (17.072, 6.696, (1.58913, 61.14)),
        (-41.817, 0.379, None),
        (37.316, 4.232, (1.497, 81.61)),
        (-38.028, 0.1, None),  # 20
        (7385.309, 0.8, (1.91082, 35.25)),
        (11.565, 6.395, (1.497, 81.61)),
        (-39.166, d23, None),
        (888.684, 0.7, (1.71999, 50.23)),
        (13.659, 1.8, (1.8081, 22.76)),  # 25
        (18.913, d26, None),
        (36.24, 6.0, (1.497, 81.61)),
        (-44.083, 15.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10656398B2/example-1")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
