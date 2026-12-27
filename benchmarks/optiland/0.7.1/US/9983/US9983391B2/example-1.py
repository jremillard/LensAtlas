"""US9983391B2/example-1: zoom lens, 19 elements, 9.27 to 130.944 mm, f/4.12 to 5.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d24, d27, d31, d33
    1: (9.2697, 4.12, 42.64411, 2.1, 24.49494, 4.83432, 1.16379, 1.60333, 14.049362),
    2: (17.98478, 5.04, None, 13.5151, 14.93344, 4.83333, 1.16478, 11.92048, 14.049371),
    3: (35.07599, 5.76, None, 27.2715, 8.94342, 3.99353, 2.00458, 20.22794, 14.049411),
    4: (79.4964, 5.77, None, 40.97034, 3.50414, 3.1, 2.89811, 27.23252, 14.049713),
    5: (130.94357, 5.78, None, 47.34606, 1.5, 4.83058, 1.16753, 32.06948, 14.050379),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-10.0, 8.23003e-05, -8.48619e-07, 4.81601e-09, -1.21118e-11, -3.7103e-14),
    12: (6.1463, -1.75054e-07, -2.79453e-07, -6.78452e-10, 3.65328e-12, 0.0),
    25: (0.0, -4.54869e-05, -1.13234e-08, -2.742e-09, 2.72745e-11, 0.0),
    33: (0.0, 3.84906e-05, -1.38988e-07, 5.70664e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d24, d27, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (138.7561, 1.635, (1.90366, 31.27)),  # 1
        (42.7802, 8.2143, (1.49782, 82.57)),
        (-302.035, 0.1, None),
        (44.5217, 4.777, (1.816, 46.59)),
        (271.5483, d5, None),  # 5
        (500.0, 1.0, (1.85135, 40.1)),
        (8.1506, 4.9434, None),
        (-14.9679, 1.0, (1.883, 40.66)),
        (-40.3672, 0.1, None),
        (51.0611, 3.3538, (1.80809, 22.74)),  # 10
        (-13.1253, 1.0, (1.85135, 40.1)),
        (-56.0605, d12, None),
        (INF, 1.0, None),  # 13: stop
        (16.8549, 1.0, (2.001, 29.13)),
        (12.8453, 2.3167, (1.5168, 63.88)),  # 15
        (-344.8312, 0.2826, None),
        (16.718, 3.8814, (1.5168, 63.88)),
        (-102.0119, 1.8, None),
        (-31.7646, 1.773, (1.95, 29.37)),
        (-12.0, 1.0, (1.7725, 49.62)),  # 20
        (47.5308, 1.8, None),
        (56.8994, 2.7389, (1.5168, 63.88)),
        (-10.1297, 1.0, (2.00069, 25.46)),
        (-20.0855, d24, None),
        (19.9643, 1.0, (1.83441, 37.28)),  # 25
        (12.9126, 3.359, (1.48749, 70.32)),
        (-20.6924, d27, None),
        (-36.7881, 1.0, (1.883, 40.66)),
        (22.904, 2.1715, None),
        (18.3642, 1.8393, (1.68893, 31.16)),  # 30
        (74.4874, d31, None),
        (-62.3494, 1.0, (1.58313, 59.46)),
        (-39.0765, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9983391B2/example-1")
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
