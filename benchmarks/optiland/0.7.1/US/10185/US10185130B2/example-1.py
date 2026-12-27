"""US10185130B2/example-1: zoom lens, 20 elements, 9.27 to 130.951 mm, f/3.62 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d27, d33, d35
    1: (9.27006, 3.62, 42.35293, 1.99992, 26.66183, 1.50002, 2.49955, 13.849228),
    2: (35.10507, 4.86, None, 27.74462, 8.84274, 3.35186, 19.42198, 13.849704),
    3: (130.95123, 5.8, None, 49.07741, 1.60231, 1.50007, 34.34914, 13.84976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-9.9044, 2.59493e-05, -1.90094e-08, -1.65609e-09, 1.17227e-11, -3.3178e-14),
    11: (10.0, -5.42096e-05, -3.10136e-07, 1.12406e-09, -6.77479e-11, 0.0),
    19: (0.0, -9.95519e-06, -1.63819e-07, 7.91554e-09, -7.12206e-11, 0.0),
    24: (0.0, 6.12158e-05, 9.54377e-08, 7.65997e-09, -1.66332e-10, 0.0),
    35: (0.0, 4.40945e-05, 4.55406e-08, -1.64694e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d27, d33, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (140.5647, 1.635, (1.90366, 31.27)),  # 1
        (45.6913, 7.6885, (1.49782, 82.57)),
        (-284.3669, 0.1, None),
        (44.855, 4.5326, (1.804, 46.6)),
        (209.3179, d5, None),  # 5
        (500.0, 0.1, (1.55389, 38.09)),
        (190.3219, 1.0, (1.883, 40.66)),
        (8.9187, 4.3652, None),
        (-114.5251, 4.6494, (1.80809, 22.74)),
        (-9.8911, 1.0, (1.85135, 40.1)),  # 10
        (-141.3941, d11, None),
        (INF, 1.0, None),  # 12: stop
        (22.3603, 1.7845, (1.58913, 61.22)),
        (187.8269, 0.2763, None),
        (15.7519, 1.9659, (1.48749, 70.31)),  # 15
        (-148.6118, 1.8, None),
        (-28.8021, 2.7134, (1.90366, 31.27)),
        (-9.8324, 1.0, (1.80139, 45.46)),
        (41.1794, 1.8, None),
        (37.0997, 2.9939, (1.59319, 67.9)),  # 20
        (-10.2317, 1.0, (2.00069, 25.46)),
        (-15.2899, 0.1, None),
        (-37.4207, 1.6662, (1.85135, 40.1)),
        (-4390.3946, 5.9, None),
        (15.4513, 1.0, (2.001, 29.14)),  # 25
        (10.6501, 3.5906, (1.618, 63.34)),
        (-71.8553, d27, None),
        (-69.6397, 1.0, (1.883, 40.66)),
        (20.2769, 1.8596, None),
        (-24.0135, 1.0, (1.90265, 35.73)),  # 30
        (-41.9476, 0.2011, None),
        (29.1388, 2.4495, (1.69895, 30.13)),
        (-43.6887, d33, None),
        (-46.1581, 0.9998, (1.58313, 59.44)),
        (-30.3822, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185130B2/example-1")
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
