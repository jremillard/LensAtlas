"""US20110286106A1/embodiment-1: zoom lens, 19 elements, 18.467 to 193.797 mm, f/3.58 to 6.47.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d25, d29, d33
    1: (18.4671, 3.58, 1, 25.4255, 1.4, 9.5946, 18.3076),
    2: (69.9995, None, 34.0712, 6.345, 4.7187, 6.2759, 40.0562),
    3: (193.7966, 6.47, 64.3105, 1.7, 1.4999, 9.4947, 53.5093),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 2.00246e-05, -4.07575e-08, 1.35108e-10, 2.54007e-13),
    16: (-1.6765, 1.73663e-05, -1.78587e-09, 1.55565e-09, 5.28154e-12),
    17: (0.0, 4.00586e-05, -8.5783e-08, 2.49011e-09, -1.89872e-13),
    20: (0.0, -1.59299e-05, 4.84995e-08, -1.30605e-09, 9.03492e-12),
    29: (0.0, -2.10416e-05, 1.08897e-07, -6.5254e-09, 5.298e-11),
}  # fmt: skip


def rows(d5, d14, d25, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (140.6286, 1.5, (1.90366, 31.31)),  # 1
        (72.7778, 7.2029, (1.497, 81.61)),
        (-395.7178, 0.2, None),
        (61.5306, 5.5571, (1.618, 63.39)),
        (221.7716, d5, None),  # 5
        (90.6266, 0.2, (1.5146, 49.96)),
        (60.6266, 1.2, (1.90366, 31.31)),
        (13.8208, 7.5749, None),
        (-21.7485, 0.9, (1.83481, 42.72)),
        (240.9339, 0.2, None),  # 10
        (52.229, 3.5618, (1.92286, 20.88)),
        (-28.3941, 1.5245, None),
        (-17.839, 0.8, (1.83481, 42.72)),
        (-33, d14, None),
        (INF, 1.0, None),  # 15: stop
        (18.4782, 4.0353, (1.61881, 63.85)),
        (-48.5651, 0.7167, None),
        (41.8835, 0.9, (1.7725, 49.62)),
        (22.8773, 2.9125, None),
        (33.2873, 3.3, (1.59201, 67.02)),  # 20
        (-25.5242, 0.8, (1.84666, 23.78)),
        (-41.3225, 0.526, None),
        (265.5713, 0.8, (1.90366, 31.31)),
        (14.7745, 4.4219, (1.51742, 52.15)),
        (-21.3443, d25, None),  # 25
        (-1799.6857, 2.2, (1.72825, 28.32)),
        (-20.2692, 0.7, (1.6968, 55.46)),
        (16.8599, 0.25, (1.5146, 49.96)),
        (18.1394, d29, None),
        (24.6924, 4.7278, (1.48749, 70.44)),  # 30
        (-34.7332, 0.5818, None),
        (-25.1727, 1.0, (1.83481, 42.72)),
        (-195.8334, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20110286106A1/embodiment-1")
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
