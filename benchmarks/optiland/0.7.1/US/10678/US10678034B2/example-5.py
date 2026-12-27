"""US10678034B2/example-5: zoom lens, 18 elements, 16.4 to 34 mm, f/2.81 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d21, d24, d32
    1: (16.4, 2.81, 54.1, 25.802, 3.0, 2.0, 13.764, 25.292),
    2: (23.5, 2.81, None, 11.237, 11.092, 5.157, 9.499, 29.551),
    3: (34.0, 2.87, None, 2.0, 19.651, 8.625, 1.2, 37.861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9409e-06, -1.49023e-09, -3.81067e-12, 6.84376e-15),
    2: (-1.0, 6.00339e-06, 2.07998e-09, 7.93413e-11, -2.62472e-13),
    3: (0.0, -3.68171e-06, -3.47017e-09, 4.98784e-11, -2.14759e-13),
    21: (0.0, 2.76768e-06, -5.47451e-09, 1.50258e-11, -4.82676e-14),
    24: (0.0, -4.45941e-06, 2.05441e-09, 2.73993e-11, -5.84691e-14),
    27: (0.0, 1.45862e-06, -4.9428e-09, -2.35002e-11, 5.70437e-14),
    32: (0.0, 1.61827e-05, 1.00472e-08, -2.9172e-11, 1.40466e-13),
}  # fmt: skip


def rows(d8, d16, d21, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (207.85739, 3.0, (1.7669, 46.9)),  # 1
        (16.7164, 12.075, None),
        (-126.6495, 1.7, (1.7669, 46.9)),
        (138.69829, 1.9, None),
        (-305.30737, 1.7, (1.497, 81.7)),  # 5
        (49.66923, 1.2, None),
        (48.16519, 5.621, (1.7552, 27.6)),
        (-201.97549, d8, None),
        (42.04729, 8.608, (1.64769, 33.7)),
        (-374.37994, 0.1, None),  # 10
        (49.19749, 1.0, (1.84666, 23.8)),
        (19.13552, 4.835, (1.60342, 38)),
        (51.73593, 6.063, None),
        (46.6656, 6.999, (1.497, 81.7)),
        (-31.81612, 1.4, (1.84666, 23.8)),  # 15
        (-46.26169, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-41.32099, 1.3, (1.90366, 31.3)),
        (-114.37285, 0.1, None),
        (118.37175, 3.171, (1.84666, 23.8)),  # 20
        (-71.92314, d21, None),
        (-71.2895, 1.3, (1.804, 46.6)),
        (28.48969, 3.132, (1.80518, 25.4)),
        (57.8294, d24, None),
        (32.18491, 7.336, (1.497, 81.7)),  # 25
        (-48.06359, 0.1, None),
        (101.54911, 8.015, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),
        (-184.91003, 0.5, None),
        (50.32451, 6.043, (1.497, 81.7)),  # 30
        (-60.0, 2.0, (1.8061, 41)),
        (136.26267, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10678034B2/example-5")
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
