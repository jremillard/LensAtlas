"""US7339744B2/embodiment-1: zoom lens, 8 elements, 6.454 to 18.62 mm, f/3.22 to 6.03. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d7, d13, d15
    1: (6.454, 3.22, 13.61, 3, 2.73),
    2: (10.602, 4.4, 8.07, 3.09, 8.18),
    3: (18.62, 6.03, 2, 9.8, 7.53),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    2: (0.0, -0.0001313, 2.97528e-05, -2.75471e-06, 1.20347e-07, -2.02603e-09),
    9: (0.0, -0.000758378, -5.07344e-05, 1.8646e-06, -3.68215e-07, 0.0),
    10: (0.0, -0.000363767, -4.26261e-05, 4.29324e-07, -1.75891e-07, 0.0),
    16: (0.0, -0.000623936, 0.000137158, -1.02433e-05, 2.65418e-07, 0.0),
    17: (0.0, -0.000164033, 8.38956e-05, -2.36184e-06, -2.1426e-07, 9.65083e-09),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-67.1, 1.2, (1.81474, 37.03)),  # 1
        (9.884, 1.5, None),
        (INF, 7.3, (1.804, 46.57)),
        (INF, 0.8, None),
        (12.008, 1.0, (1.72916, 54.68)),  # 5
        (7.519, 1.69, (1.84666, 23.78)),
        (12.236, d7, None),
        (INF, 0.7, None),  # 8: stop
        (10.781, 2.43, (1.58913, 61.25)),
        (-10.394, 0.1, None),  # 10
        (8.942, 3.05, (1.816, 46.62)),
        (-8.006, 0.73, (1.90366, 31.31)),
        (5.267, d13, None),
        (11.734, 1.2, (1.6516, 58.55)),
        (6.22, d15, None),  # 15
        (23.546, 2.7, (1.52542, 55.78)),
        (-9.313, 1.4, None),
        (INF, 0.88, (1.54771, 62.84)),
        (INF, 0.89, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.62, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7339744B2/embodiment-1")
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
