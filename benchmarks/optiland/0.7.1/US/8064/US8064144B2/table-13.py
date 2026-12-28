"""US8064144B2/table-13: zoom lens, 11 elements, 4.749 to 91.7 mm, f/2.91 to 4.58. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7492, 2.90658, 38.8247, 0.6, 28.1807, 4.5971, 7.333, 0.925943),
    2: (30.0052, 3.72119, 6.8503, 21.4792, 4.9031, 6.3517, 14.7944, 0.901492),
    3: (91.6997, 4.58238, 2.2304, 30.0457, 2.1, 21.1363, 4.5758, 0.895624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.79768e-05, -2.12141e-07, -7.61782e-09, 4.77942e-11),
    7: (0.0, 6.66509e-05, -2.93266e-06, 2.74874e-07, -5.69183e-09),
    15: (0.0, -4.94612e-04, -7.34009e-06, -9.58053e-07, 2.3696e-08),
    18: (0.0, -1.70925e-05, 1.22307e-06, -1.87306e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (54.95769, 1.15, (1.84666, 23.8)),  # 1
        (33.68335, 5.331, (1.497, 81.6)),
        (-358.2696, 0.15, None),
        (29.22272, 3.4, (1.72916, 54.7)),
        (71.95118, d5, None),  # 5
        (200.9995, 1.4, (1.8047, 41)),
        (7.36029, 4.0, None),
        (-33.58337, 0.8, (1.7725, 49.6)),
        (13.29976, 0.6939, None),
        (13.65144, 2.1, (1.92286, 20.9)),  # 10
        (162.1192, d11, None),
        (INF, 1.2, None),  # 12: stop
        (6.66982, 2.0, (1.497, 81.6)),
        (75.59153, 2.6, None),
        (13.37576, 1.7, (1.74993, 45.4)),  # 15
        (-11.69083, 0.45, (1.8061, 33.3)),
        (9.13583, d17, None),
        (16.30295, 2.9, (1.60602, 57.4)),
        (-12.5023, 0.55, (1.68893, 31.2)),
        (-38.77835, d20, None),  # 20
        (INF, 0.9, (1.51633, 64)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-13")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
