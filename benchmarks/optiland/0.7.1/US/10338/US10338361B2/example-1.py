"""US10338361B2/example-1: zoom lens, 15 elements, 8.268 to 17.243 mm, f/2.9 to 3.99. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d16, d19, d24, d26
    1: (8.2678, 2.90468, 53.1986, 22.8204, 1.3, 6.8084, 0.9372, 14.1602),
    2: (11.6445, 3.56972, None, 10.6305, 3.3512, 4.7573, 4.8164, 14.155102),
    3: (17.2434, 3.98898, None, 1.5141, 5.8971, 2.2116, 12.2095, 14.145725),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.05646, 1.80845e-05, -8.08328e-07, 7.06416e-09, -2.77284e-11, 4.27081e-14, 0.0),
    4: (-0.525385, -4.82252e-05, -1.81753e-06, 1.3993e-08, -5.48449e-11, -3.85433e-25, 0.0),
    8: (10.0, -7.26578e-05, 2.10308e-06, 5.12892e-09, 1.08723e-09, 2.7356e-28, 0.0),
    9: (0.386971, -2.38905e-05, 9.02331e-07, 3.54795e-09, 2.42127e-10, 1.36731e-27, 0.0),
    20: (-0.00959638, -1.07465e-05, -9.96899e-08, 2.16846e-09, -3.81151e-11, -2.77388e-24, 0.0),
    21: (-0.344812, 7.32993e-05, -2.76039e-07, 2.87734e-09, -3.77924e-11, -3.51797e-26, 0.0),
    25: (-4.95556, 3.50432e-05, 1.14639e-07, -7.59685e-10, -4.78542e-12, -2.89187e-25, -1.27904e-27),
    26: (9.46636, 4.34406e-05, 1.11655e-07, -4.89866e-10, -8.0605e-12, 3.73554e-24, -1.8099e-27),
}  # fmt: skip


def rows(d7, d16, d19, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (47.2871, 1.5, (1.8042, 46.5)),  # 1
        (16.1336, 3.9388, None),
        (20.0, 2.2, (1.58699, 59.5)),
        (9.129, 8.3675, None),
        (-54.566, 1.0, (1.55032, 75.5)),  # 5
        (16.1918, 4.8, (1.83481, 42.7)),
        (169.0148, d7, None),
        (-23.061, 2.85, (1.58699, 59.5)),
        (-14.426, 3.1066, None),
        (INF, 1.6636, None),  # 10: stop
        (-486.4765, 2.89, (1.84666, 23.8)),
        (-9.1389, 1.2385, (2.001, 29.1)),
        (15.3236, 4.15, (1.65412, 39.7)),
        (-20.5805, 0.3, None),
        (32.451, 4.1583, (1.497, 81.6)),  # 15
        (-14.577, d16, None),
        (459.5196, 2.312, (1.94595, 18)),
        (-18.5608, 0.5, (1.84666, 23.8)),
        (22.9565, d19, None),
        (18.695, 6.23, (1.497, 81.5)),  # 20
        (-15.919, 0.4995, None),
        (-23.7695, 0.7, (1.8061, 33.3)),
        (11.8685, 2.91, (1.62041, 60.3)),
        (27.7836, d24, None),
        (38.85, 4.19, (1.68893, 31.1)),  # 25
        (-82.334, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338361B2/example-1")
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
