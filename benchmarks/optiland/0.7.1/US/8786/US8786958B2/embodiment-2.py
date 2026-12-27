"""US8786958B2/embodiment-2: zoom lens, 8 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (14.4901, 3.64074, 40.4927, 18.9211, 2.7282, 4.6867, 14.198862),
    2: (24.2339, 5.3047, None, 7.5672, 8.4782, 5.5992, 14.199142),
    3: (40.5301, 5.82455, None, 0.7785, 17.75, 7.1264, 14.199362),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.9998e-05, -1.04256e-07, 0.0, 0.0),
    2: (0.0, -6.96893e-05, 1.56825e-07, 0.0, 0.0),
    3: (0.0, -1.27736e-04, 3.82918e-08, 3.40099e-09, 1.5294e-11),
    4: (0.0, -1.27866e-04, -3.91493e-08, 0.0, 0.0),
    5: (0.0, -1.22736e-04, 2.80029e-07, 0.0, 0.0),
    6: (0.0, -1.87434e-05, 7.93029e-07, 6.67886e-09, -1.0649e-10),
    11: (0.0, 6.74583e-05, 2.66175e-06, 0.0, 0.0),
    12: (0.0, 1.47632e-04, 2.24492e-06, -4.80293e-08, -3.38541e-09),
    13: (0.0, -1.23586e-05, -7.1756e-07, 0.0, 0.0),
    14: (0.0, 5.15318e-06, -7.41915e-07, 0.0, 0.0),
    15: (0.0, -2.58144e-05, 3.97612e-07, -1.98671e-09, 5.32957e-12),
    16: (0.0, -2.41032e-05, 2.20393e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (1000.0, 0.9, (1.80139, 45.4)),  # 1
        (9.998, 3.6458, None),
        (17.1661, 1.6586, (2.0196, 21.5)),
        (29.1121, d4, None),
        (16.4263, 1.9777, (1.694, 56.3)),  # 5
        (-37.2029, 1.0099, None),
        (INF, 3.0952, None),  # 7: stop
        (15.7737, 0.4, (1.8061, 33.3)),
        (6.7005, 3.0819, (1.497, 81.6)),
        (-12.1564, 0.5, None),  # 10
        (-51.8492, 0.4, (1.54, 56)),
        (13.417, d12, None),
        (-45.6719, 0.6, (1.854, 40.4)),
        (27.2499, d14, None),
        (49.8037, 3.6435, (1.88202, 37.2)),  # 15
        (-35.9803, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786958B2/embodiment-2")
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
