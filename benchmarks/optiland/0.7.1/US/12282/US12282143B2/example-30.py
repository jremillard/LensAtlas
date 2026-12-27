"""US12282143B2/example-30: zoom lens, 19 elements, 28.84 to 97.02 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d16, d22, d27
    1: (28.84, 4.12, 44.7, 1.11, 38.88, 1.0, 34.54),
    2: (97.02, 4.12, None, 39.03, 0.96, 23.12, 12.42),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.8103769e-06, -2.6260705e-09, -2.7580166e-12, 1.429454e-14, -6.1592455e-18, -1.0439477e-21, 7.1900429e-25, -5.9330353e-26, 7.5501812e-29),
    9: (0.0, -3.4913359e-06, 8.8962827e-09, -1.2650454e-10, 4.6928989e-13, 3.7598758e-16, -8.9337588e-18, -1.0012408e-21, 1.7316078e-22, -3.6410575e-25),
    18: (0.0, -3.0385781e-06, 5.5841872e-09, -9.695945e-12, -5.2456811e-15, 1.0343941e-16, 4.7569906e-20, -1.6077212e-21, 5.356247e-25, -5.0373702e-27),
    19: (0.0, 6.1022922e-06, 5.1690209e-09, -7.5068623e-12, 2.3551235e-14, 2.8780706e-18, -2.093295e-19, -2.3190314e-22, -1.4010365e-24, -3.0189762e-27),
    28: (0.0, 6.9321768e-07, 4.2526276e-09, 1.2433401e-12, 3.2347951e-14, -1.7601236e-17, 4.6917315e-20, -2.8257138e-22, 1.6948147e-25, -3.575742e-28),
    29: (0.0, 1.2106909e-06, 1.2331595e-09, 8.3612426e-12, -5.4161911e-16, 3.9019433e-17, -1.2734365e-23, -1.2750254e-26, -5.1127408e-25, 7.404439e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (-281.7673, 3.0991, (1.85883, 30)),  # 1
        (210.8435, 12.5652, (1.56908, 71.34)),
        (-161.9452, 0.0304, None),
        (137.2682, 4.7274, (1.883, 40.8)),
        (311.2502, 0.0303, None),  # 5
        (75.6875, 5.9966, (1.8485, 43.79)),
        (134.941, d7, None),
        (257.3386, 2.5008, (1.85135, 40.1)),
        (21.1408, 14.571, None),
        (-24.8494, 1.4991, (1.61997, 63.88)),  # 10
        (1367.2563, 0.1669, None),
        (-16772.9676, 3.5215, (1.5168, 64.2)),
        (-52.6635, 1.5122, (1.56908, 71.34)),
        (105.1318, 0.139, None),
        (84.2373, 5.2315, (1.5927, 35.27)),  # 15
        (-42.1562, d16, None),
        (INF, 1.2395, None),  # 17: stop
        (39.5616, 6.4113, (1.4971, 81.56)),
        (-82.033, 2.6791, None),
        (65.7346, 1.3503, (1.95, 29.37)),  # 20
        (31.1735, 13.072, (1.497, 81.61)),
        (-38.3779, d22, None),
        (-73.9666, 0.9998, (1.6386, 63.43)),
        (21.387, 5.3373, (1.5927, 35.27)),
        (-48.9739, 0.0303, None),  # 25
        (-85.5704, 1.0002, (1.6956, 59.05)),
        (51.4235, d27, None),
        (-138.2592, 4.3508, (1.58313, 59.38)),
        (-44.1131, 0.0291, None),
        (168.7394, 10.7735, (1.43875, 94.66)),  # 30
        (-29.4197, 0.9824, None),
        (-27.4112, 1.7991, (1.8061, 33.27)),
        (217.0826, 0.7189, None),
        (132.6854, 11.2969, (1.52841, 76.45)),
        (-37.7104, 13.7468, None),  # 35
        (INF, 4.9, (1.51633, 64.05)),
        (INF, 39.9343, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-30")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
