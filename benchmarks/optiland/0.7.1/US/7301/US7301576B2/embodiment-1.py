"""US7301576B2/embodiment-1: zoom lens, 9 elements, 3.315 to 9.504 mm, f/2.86 to 4.53. Optiland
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

POSITIONS = {  # focal length, F-number, d4, d8, d9, d14, d16, d20
    1: (3.31484, 2.8634, 0.71912, 4.66118, 3.98987, 0.99172, 0.86249, 0.64778),
    2: (5.61627, 3.5902, 2.82135, 2.5535, 2.38785, 2.60884, 0.86226, 0.63255),
    3: (9.50358, 4.5306, 4.73242, 0.64782, 0.7191, 4.26108, 0.86394, 0.64769),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8
    1: (0.0, 0.0025676, -6.2005e-05, 1.189e-06),
    3: (0.0, -0.0013981, 7.4261e-06, 1.3153e-07),
    5: (0.0, -0.0022808, 0.0006674, -5.4806e-05),
    6: (0.0, -0.00504, 0.00092907, -0.00011383),
    10: (0.0, -0.0024253, -7.7e-05, -2.7271e-05),
    11: (0.0, 0.00054258, -8.1053e-05, -2.581e-06),
    17: (0.0, 0.00035183, 0.00011576, -2.5892e-05),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-6.8055, 5.904, (1.80518, 25.42)),  # 1
        (INF, 0.108, None),
        (6.9176, 1.656, (1.788, 47.37)),
        (-26.3233, d4, None),
        (-8.8537, 0.576, (1.7432, 49.34)),  # 5
        (3.647, 0.432, None),
        (5.2606, 1.08, (1.84666, 23.78)),
        (21.8136, d8, None),
        (INF, d9, None),  # 9: stop
        (7.4954, 4.2382, (1.6935, 53.21)),  # 10
        (-4.9961, 0.108, None),
        (6.0853, 1.7991, (1.51742, 52.43)),
        (-7.7353, 0.504, (1.84666, 23.78)),
        (2.988, d14, None),
        (4.3888, 1.296, (1.48749, 70.23)),  # 15
        (6.9896, d16, None),
        (6.3039, 1.296, (1.58423, 30.49)),
        (INF, 0.504, None),
        (INF, 0.432, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7301576B2/embodiment-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
