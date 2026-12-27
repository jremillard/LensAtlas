"""US9904042B2/embodiment-3: zoom lens, 15 elements, 3.71 to 207.799 mm, f/2.9 to 6.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27, d29
    1: (3.71, 2.90055, 47.5795, 0.7, 37.9693, 1.3, 3.8687, 2.0, 5.8731, 0.869122),
    2: (27.7631, 5.14453, None, 38.0, 8.0576, 19.4149, 5.0, 2.3, 2.0955, 0.893808),
    3: (207.7995, 6.09905, None, 68.0438, 1.5, 9.4993, 16.4666, 16.0, 1.0, 0.814887),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.00449e-04, 4.14158e-06, -1.1309e-07, 7.71897e-10),
    10: (0.0, 8.3484e-05, 1.96741e-06, -8.66211e-08, 7.18477e-10),
    14: (-1.68898, 1.02874e-04, 1.69686e-07, 2.74156e-08, -6.65038e-10),
    15: (0.0, 1.24422e-04, -1.58596e-07, 2.3256e-08, -6.94722e-10),
    22: (0.0, 1.51005e-05, 6.06276e-07, -1.0949e-09, -1.37441e-10),
    26: (0.0, -5.46739e-04, 4.53405e-05, -2.04305e-06, 4.00236e-08),
    27: (0.0, -3.92063e-04, 5.70284e-05, -2.4864e-06, 4.66694e-08),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (101.0466, 1.7, (1.8061, 33.3)),  # 1
        (50.2984, 0.01, (1.56732, 42.8)),
        (50.2984, 4.5989, (1.497, 81.6)),
        (-915.7743, 0.2, None),
        (47.5736, 3.3584, (1.59282, 68.6)),  # 5
        (151.3044, d6, None),
        (90.0269, 1.0, (1.8042, 46.5)),
        (8.4106, 5.9603, None),
        (-13.6797, 0.7, (1.772, 50)),
        (39.2994, 0.2, None),  # 10
        (27.4655, 2.0283, (1.94595, 18)),
        (-61.8872, d12, None),
        (INF, 0.5, None),  # 13: stop
        (11.7192, 2.9654, (1.60602, 57.4)),
        (-36.4588, 2.184, None),  # 15
        (26.1999, 1.7938, (1.497, 81.6)),
        (-28.2922, 0.01, (1.56732, 42.8)),
        (-28.2922, 0.5, (1.8061, 33.3)),
        (10.2598, 1.7532, None),
        (16.7628, 3.1006, (1.497, 81.6)),  # 20
        (-13.3924, d21, None),
        (25.3706, 0.5, (1.497, 81.6)),
        (15.8278, d23, None),
        (-13.0936, 0.5, (1.497, 81.6)),
        (-63.2492, d25, None),  # 25
        (26.8417, 2.2819, (1.5441, 56.1)),
        (-12.2303, d27, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9904042B2/embodiment-3")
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
