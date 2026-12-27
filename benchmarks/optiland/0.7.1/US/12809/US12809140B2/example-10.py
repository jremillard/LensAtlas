"""US12809140B2/example-10: zoom lens, 17 elements, 17.82 to 279.76 mm, f/3.51 to 6.3. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d21, d23, d32
    1: (17.82, 3.51, 0.6954, 36.0032, 1.194, 16.7468, 12.0016),
    2: (60.59, 4.9, 24.2224, 14.0044, 4.1012, 8.1905, 42.6813),
    3: (279.76, 6.3, 85.6878, 0.6988, 6.4311, 7.1543, 49.6905),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (-6.0000063, 1.5769855e-05, -2.6926616e-08, 7.2311241e-10, -2.4230934e-12, 1.9225096e-14),
    23: (-5.270673, 1.7824393e-05, 2.7180323e-08, -3.3621024e-10, 5.2107118e-12, 1.858603e-14),
    24: (-1.98909244, -4.338934e-06, 5.4927995e-08, -1.7626537e-09, 1.0316055e-11, -3.7814307e-14),
    25: (0.2625823, 2.8115011e-05, -5.8918119e-08, -5.6963767e-10, -1.6417198e-13, -4.2667688e-15),
    26: (4.0000089, 1.5274298e-05, 1.3512122e-08, 8.9401155e-10, -2.444171e-11, 8.3219945e-14),
    27: (-1.54704779, 2.3264271e-05, 2.3757083e-08, 1.1176116e-09, -3.4308342e-11, 1.1578037e-13),
}  # fmt: skip


def rows(d5, d13, d21, d23, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (172.1092, 1.4935, (1.95675, 33.02)),  # 1
        (90.4449, 6.1966, (1.49837, 81.4)),
        (-320.1346, 0.1, None),
        (92.5186, 4.5505, (1.55919, 72.14)),
        (1088.4412, d5, None),  # 5
        (198.7507, 0.8077, (1.90933, 37.87)),
        (23.7443, 4.6397, None),
        (-65.7758, 0.7113, (1.73447, 55.76)),
        (23.4591, 0.0998, None),
        (23.9613, 4.4325, (1.88221, 21.15)),  # 10
        (-190.4694, 1.909, None),
        (-29.3329, 0.6811, (1.93816, 34.92)),
        (-60.4261, d13, None),
        (36.2658, 4.1469, (1.70744, 29.63)),
        (-66.6877, 3.8357, None),  # 15
        (INF, 1.5, None),  # 16: stop
        (28.5397, 4.837, (1.44022, 90.25)),
        (-26.5835, 0.6402, (1.99518, 21.85)),
        (114.4019, 0.0998, None),
        (26.876, 3.4325, (1.4979, 81.47)),  # 20
        (-114.5468, d21, None),
        (-78.2128, 0.6399, (1.54856, 73.75)),
        (40.9592, d23, None),
        (20.4328, 5.8037, (1.73723, 55.48)),
        (-37.8155, 1.1924, None),  # 25
        (8327.7815, 0.6674, (1.84999, 34.9)),
        (17.1108, 1.604, None),
        (36.7997, 7.6937, (1.82014, 23.99)),
        (-13.2621, 0.6628, (1.93317, 35.43)),
        (-339.4792, 2.3308, None),  # 30
        (-29.4882, 0.6713, (1.93067, 35.69)),
        (-88.6919, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-10")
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
