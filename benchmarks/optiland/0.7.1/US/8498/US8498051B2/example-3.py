"""US8498051B2/example-3: zoom lens, 16 elements, 7.35 to 74.5 mm, f/3.69 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d23, d30, d32
    1: (7.35, 3.69, 39.2, 1.2285, 13.9807, 2.996, 2.0137, 1.761297),
    2: (26.7, 5.08, None, 18.3628, 4.5865, 1.2072, 14.9775, 1.761345),
    3: (74.5, 5.57, None, 31.4442, 0.9995, 0.9963, 19.0649, 1.761031),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.0197, -7.9393e-07, -1.0569e-06, 1.4452e-08, 2.072e-10),
    20: (-0.8992, 4.3959e-05, -1.186e-07, 3.8031e-07, -2.4485e-08),
    25: (-6.6785, 2.3327e-04, 1.0279e-06, -4.8588e-08, 8.7061e-10),
}  # fmt: skip


def rows(d5, d13, d23, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (67.5315, 2.0, (1.85026, 32.35)),  # 1
        (33.4047, 6.5, (1.49782, 82.52)),
        (-381.5022, 0.1, None),
        (32.5444, 4.0, (1.603001, 65.44)),
        (200.3752, d5, None),  # 5
        (70.0, 0.9, (1.77377, 47.18)),
        (7.0999, 3.5, None),
        (-20.2833, 0.9, (1.816, 46.62)),
        (24.691, 0.1, None),
        (13.7828, 2.8, (1.84666, 23.78)),  # 10
        (-18.9991, 0.4, None),
        (-13.175, 0.9, (1.816, 46.62)),
        (74.5011, d13, None),
        (INF, 0.4, None),  # 14: stop
        (12.2399, 2.0, (1.603001, 65.44)),  # 15
        (-26.3127, 0.1, None),
        (13.1192, 2.0, (1.49782, 82.56)),
        (-15.4816, 0.8, (1.755199, 27.51)),
        (INF, 1.5, None),
        (-14.9175, 0.9, (1.77377, 47.18)),  # 20
        (20.2985, 1.5, (1.805181, 25.42)),
        (60.5033, 1.0, None),
        (INF, d23, None),
        (12.7064, 2.2, (1.6935, 53.22)),
        (-28.4147, 0.1, None),  # 25
        (15.8926, 2.2, (1.48749, 70.23)),
        (-12.0468, 0.9, (1.799516, 42.22)),
        (12.352, 6.0, None),
        (19.2289, 2.0, (1.51633, 64.14)),
        (-400.0, d30, None),  # 30
        (INF, 2.0, (1.54437, 70.51)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8498051B2/example-3")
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
