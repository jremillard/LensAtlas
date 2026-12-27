"""US8000025B2/table-23: zoom lens, 13 elements, 4.65 to 52.085 mm, f/3.4 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (4.6499, 3.40109, 40.6107, 0.3, 18.9756, 4.6225, 3.0528, 0.960643),
    2: (14.9976, 4.57355, None, 9.4768, 6.8855, 4.0673, 8.5565, 0.944388),
    3: (52.0854, 5.84643, None, 18.9347, 1.0, 13.9922, 4.473, 0.870387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.44859e-06, -3.16138e-09, -4.46348e-11, 1.30269e-13),
    10: (0.0, -1.36503e-04, -7.12314e-07, -3.65563e-08, -2.35003e-09),
    14: (-1.18891, -7.28073e-04, -9.31333e-05, 7.94547e-07, -7.01384e-07),
    20: (0.0, -1.01241e-04, 7.25117e-06, -1.67079e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (20.9829, 0.75, (1.80518, 25.5)),  # 1
        (13.8878, 0.01, (1.56732, 42.8)),
        (13.8878, 4.375, (1.6655, 55.3)),
        (INF, d4, None),
        (84.912, 0.4, (1.90366, 31.3)),  # 5
        (5.3932, 3.2405, None),
        (-28.2219, 0.4, (1.62299, 58.1)),
        (9.7974, 0.01, (1.56732, 42.8)),
        (9.7974, 2.1511, (2.0017, 20.6)),
        (98.54, d10, None),  # 10
        (INF, 0.3, None),  # 11: stop
        (4.6032, 2.5082, (1.48749, 70.4)),
        (-27.4769, 0.2, None),
        (6.6056, 1.7401, (1.68398, 31.2)),
        (-15.5615, 0.01, (1.56732, 42.8)),  # 15
        (-15.5615, 0.4, (2.00069, 25.5)),
        (4.8408, 0.4, None),
        (33.5738, 0.8, (1.62004, 36.3)),
        (-45.8796, d19, None),
        (10.44, 1.3051, (1.51443, 63.6)),  # 20
        (19.7182, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-23")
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
