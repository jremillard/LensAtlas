"""US10585267B2/example-2: zoom lens, 15 elements, 12.242 to 97.899 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d13, d14, d23, d26
    1: (12.242, 4.08, 0.708, 3.965, 25.802, 9.68, 0.9, 11.043),
    2: (34.009, 4.08, 22.806, 4.453, 11.353, 4.021, 7.529, 18.38),
    3: (97.899, 4.08, 45.505, 6.143, 2.298, 1.3, 18.024, 20.808),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.1764e-05, 4.7331e-08, 7.1453e-11, -7.1747e-13, 1.256e-15),
    7: (0.0, -4.4998e-05, 1.8623e-08, -4.2437e-09, 4.059e-11, -1.9223e-13),
    12: (0.0, 1.2097e-06, 2.64e-08, -1.6445e-10, 2.6161e-12, 1.9797e-14),
    13: (0.0, -5.2088e-06, 2.6431e-08, -5.6003e-11, 5.1233e-13, 4.582e-15),
    15: (0.0, -2.298e-05, 8.8907e-09, -5.158e-11, -8.985e-14, 0.0),
    16: (0.0, 1.7333e-05, 1.0089e-08, 9.0837e-11, -1.1305e-13, 0.0),
    22: (0.0, -1.5517e-05, -3.6633e-08, -2.2138e-10, 0.0, 0.0),
    23: (0.0, 1.0173e-05, -3.1768e-08, -5.2618e-11, 0.0, 0.0),
    24: (0.0, -1.9702e-06, -1.1954e-07, 3.5549e-09, -7.5025e-11, 0.0),
    27: (0.0, 2.0207e-05, -6.3313e-08, 4.7498e-10, -1.7185e-12, 0.0),
    28: (0.0, 2.7011e-05, -1.2903e-07, 7.0605e-10, -2.1109e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d14, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (68.067, 1.8, (1.90366, 31.32)),  # 1
        (48.415, 7.499, (1.497, 81.61)),
        (263.183, 0.1, None),
        (54.971, 5.608, (1.497, 81.61)),
        (250.034, d5, None),  # 5
        (190.622, 1.2, (1.80139, 45.45)),
        (12.512, 7.3, None),
        (-30.592, 1.102, (1.59282, 68.63)),
        (59.345, 0.1, None),
        (37.035, 3.711, (1.80518, 25.42)),  # 10
        (-42.495, d11, None),
        (-19.529, 0.918, (1.497, 81.61)),
        (-294.299, d13, None),
        (INF, d14, None),  # 14: stop
        (18.423, 6.377, (1.61881, 63.85)),  # 15
        (-50.998, 0.11, None),
        (34.857, 4.555, (1.497, 81.61)),
        (-51.005, 0.1, None),
        (-142.789, 0.703, (1.90043, 37.37)),
        (12.707, 3.794, (1.53775, 74.7)),  # 20
        (34.689, 0.9, None),
        (23.843, 4.075, (1.497, 81.61)),
        (-33.658, d23, None),
        (104.19, 0.8, (1.80139, 45.45)),
        (11.829, 2.1, (1.8081, 22.76)),  # 25
        (16.285, d26, None),
        (54.314, 6.0, (1.497, 81.61)),
        (-32.179, 15.457, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10585267B2/example-2")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
