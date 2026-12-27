"""US10073254B2/embodiment-1: zoom lens, 13 elements, 4.43 to 6.52 mm, f/3.33 to 3.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d20, d23, d27
    1: (4.43, 3.33, 0.41, 26.9, 1.85, 2.89, 7.0),
    2: (11.43, 4.44, 8.98, 12.62, 2.16, 5.36, 13.7),
    3: (167.3, 7.1, 34.18, 0.98, 5.04, 23.53, 2.75),
    4: (80.0, 5.43, 31.47, 2.31, 5.54, 9.96, 15.73),
    5: (6.52, 3.76, 2.78, 19.29, 1.99, 3.72, 9.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-0.0977429, -2.05823e-05, 3.53721e-06, -9.26502e-07),
    14: (0.0, 3.45712e-04, -1.45454e-05, -7.34924e-07),
    18: (-2.66556, 1.11848e-03, -2.96183e-05, -4.65797e-07),
    19: (0.0, 9.88118e-04, -2.7371e-06, 0.0),
    24: (-1.26846, -7.7055e-06, -2.5421e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d20, d23, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (54.031, 0.9, (1.91082, 35.3)),  # 1
        (27.319, 4.0, (1.497, 81.5)),
        (-647.598, 0.05, None),
        (27.628, 3.17, (1.59282, 68.6)),
        (221.133, d5, None),  # 5
        (309.173, 0.45, (1.83481, 42.7)),
        (6.139, 3.41, None),
        (-20.94, 0.35, (1.7725, 49.6)),
        (20.94, 0.05, None),
        (12.285, 1.65, (1.92286, 18.9)),  # 10
        (76.271, d11, None),
        (INF, -0.6, None),
        (6.756, 1.97, (1.4971, 81.6)),
        (92.164, 1.34, None),
        (INF, 0.76, None),  # 15: stop
        (9.46, 0.4, (2.00069, 25.5)),
        (6.646, 0.3, None),
        (10.011, 1.71, (1.4971, 81.6)),
        (-77.597, 0.1, None),
        (INF, d20, None),  # 20
        (-19.98, 0.4, (1.48749, 70.2)),
        (8.848, 0.9, (1.51742, 52.4)),
        (19.646, d23, None),
        (14.461, 3.5, (1.5316, 55.8)),
        (-14.795, 0.05, None),  # 25
        (-19.858, 0.5, (1.95906, 17.5)),
        (-34.535, d27, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10073254B2/embodiment-1")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))
