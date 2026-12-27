"""US8004585B2/embodiment-6: zoom lens, 15 elements, 14.42 to 43.661 mm, f/3.58 to 5.83. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4201, 3.58227, 40.4947, 0.4, 3.3746, 12.4637, 15.062118),
    2: (25.0932, 4.87586, None, 6.3, 3.2765, 5.1046, 25.570498),
    3: (43.6607, 5.83037, None, 21.4205, 4.554, 1.6, 31.849319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -6.79186e-06, 2.75874e-07, -8.27389e-09, 6.56929e-11),
    20: (0.0, -1.25292e-04, -3.82479e-06, 3.46565e-07, -1.23309e-08),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (42.0708, 1.2, (1.84666, 23.8)),  # 1
        (25.7906, 0.01, (1.56732, 42.8)),
        (25.7906, 7.2879, (1.8042, 46.5)),
        (149.7193, d4, None),
        (53.821, 0.7, (1.90366, 31.3)),  # 5
        (9.3873, 4.8582, None),
        (-37.126, 1.2, (1.8047, 41)),
        (32.3006, 1.1355, None),
        (21.7913, 3.0718, (1.92286, 20.9)),
        (-42.2359, d10, None),  # 10
        (-35.4846, 0.7, (1.8061, 33.3)),
        (145.2299, d12, None),
        (150.9684, 1.4028, (1.8042, 46.5)),
        (-112.8426, 1.1, None),
        (12.6253, 3.2001, (1.7433, 49.2)),  # 15
        (-21.4016, 0.01, (1.56732, 42.8)),
        (-21.4016, 0.9221, (1.84666, 23.8)),
        (149.2341, 1.2746, None),
        (INF, 6.5464, None),  # 19: stop
        (29.1207, 2.5041, (1.51443, 63.3)),  # 20
        (-7.4652, 0.01, (1.56732, 42.8)),
        (-7.4652, 0.7, (1.8042, 46.5)),
        (48.7661, 5.5135, None),
        (26.793, 2.9461, (1.48749, 70.4)),
        (-43.2702, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-6")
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
