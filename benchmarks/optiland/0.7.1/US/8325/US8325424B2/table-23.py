"""US8325424B2/table-23: zoom lens, 8 elements, 5.143 to 29.042 mm, f/3.17 to 5.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (5.1434, 3.16726, 39.9424, 0.5, 15.7039, 3.8122, 4.4189, 0.494344),
    2: (12.2384, 3.84698, None, 9.9099, 5.4929, 6.0562, 5.8852, 0.507741),
    3: (29.0417, 5.55779, None, 17.8974, 1.45, 16.2028, 2.7792, 0.49953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.07024e-04, -1.68199e-06, 1.05423e-08, 0.0),
    5: (-2.21584, 1.55616e-03, -1.26061e-05, 2.01423e-07, -1.53348e-09),
    9: (-0.425982, -7.34038e-06, 2.29644e-05, -6.67959e-06, 7.69046e-07),
    14: (0.0, 5.76025e-05, 1.05741e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (26.24654, 0.8, (1.92286, 20.9)),  # 1
        (19.47359, 2.9, (1.7725, 49.6)),
        (109.6885, d3, None),
        (-124.5321, 0.95, (1.85976, 40.6)),
        (5.25923, 1.7565, None),  # 5
        (8.20781, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (INF, 0.0, None),  # 8: stop
        (4.65332, 2.45, (1.80139, 45.4)),
        (14.95742, 0.5, (1.92286, 20.9)),  # 10
        (4.24062, 0.48, None),
        (13.11167, 1.5, (1.8042, 46.5)),
        (-19.3414, d13, None),
        (18.34229, 1.7, (1.8208, 42.7)),
        (-317.8859, d15, None),  # 15
        (INF, 1.0, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8325424B2/table-23")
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
