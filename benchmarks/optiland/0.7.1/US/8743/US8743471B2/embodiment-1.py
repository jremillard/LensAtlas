"""US8743471B2/embodiment-1: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4902, 3.64008, 40.7383, 17.0276, 2.0929, 6.4825, 14.198851),
    2: (24.2337, 5.30432, None, 6.6607, 6.564, 7.2449, 14.198662),
    3: (40.5305, 5.82465, None, 0.6, 13.4281, 9.2689, 14.197471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.93817e-05, -3.76091e-07, 0.0, 0.0),
    3: (0.0, 1.02745e-04, -2.96307e-06, 7.20352e-08, -6.88162e-10),
    4: (0.0, 8.27369e-05, -2.9246e-06, 6.16726e-08, -6.12881e-10),
    7: (0.0, -4.56841e-05, 7.79393e-08, -5.36872e-09, -1.13968e-09),
    8: (0.0, 4.14571e-05, -3.06241e-08, -1.38984e-08, -1.02011e-09),
    15: (0.0, 1e-04, -1.1379e-05, 3.01367e-07, -3.11212e-09),
    16: (0.0, 1.20867e-04, -1.18142e-05, 2.1782e-07, -1.42329e-09),
    17: (0.0, 7.69393e-05, -9.88168e-07, 1.17069e-08, -8.74673e-11),
    18: (0.0, 5.55736e-05, -1.09755e-06, 1.39235e-08, -9.84665e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (16.4038, 0.8, (1.854, 40.4)),  # 1
        (8.7051, 5.367, None),
        (-16.234, 0.5, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (22.1001, 1.2267, (1.94595, 18)),  # 5
        (40.7038, d6, None),
        (11.894, 2.0186, (1.772, 50)),
        (-1000.0, 1.0, None),
        (INF, 2.0, None),  # 9: stop
        (25.2782, 0.6036, (1.90366, 31.3)),  # 10
        (7.3355, 2.7496, (1.497, 81.6)),
        (-33.3068, 1.5, None),
        (33.7086, 1.2, (1.58144, 40.9)),
        (-92.6243, d14, None),
        (89.0187, 0.4, (1.772, 50)),  # 15
        (10.65, d16, None),
        (43.1348, 3.2014, (1.772, 50)),
        (-62.4231, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8743471B2/embodiment-1")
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
