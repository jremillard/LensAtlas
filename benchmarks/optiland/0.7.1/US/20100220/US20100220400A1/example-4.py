"""US20100220400A1/example-4: zoom lens, 18 elements, 18.5 to 195 mm, f/3.58 to 5.89. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d14, d25, d32
    1: (18.5, 3.58, 2.07, 29.4, 7.5, 38),
    2: (70.24, 5.11, 38, 11, 2, 67.28),
    3: (195, 5.89, 60, 1.8, 0.4, 80.45),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    6: (0.0, 1.85064e-05, -5.88122e-08, 1.30157e-10, -1.19816e-13),
    14: (0.0, 6.90787e-07, -1.55867e-08, -1.21063e-10, 7.0736e-13),
    21: (0.0, 8.67713e-06, 2.45288e-09, 0.0, 0.0),
    26: (0.0, -1.85346e-05, 3.98364e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (131.6264, 2.0, (1.85026, 32.35)),  # 1
        (64.5215, 8.8, (1.497, 81.61)),
        (-502.5306, 0.1, None),
        (60.4775, 6.3, (1.603, 65.47)),
        (295.9384, d5, None),  # 5
        (757.8898, 0.15, (1.55389, 38.09)),
        (150, 1.2, (1.816, 46.63)),
        (14.7418, 6.5, None),
        (-37.4285, 1.0, (1.816, 46.63)),
        (855.9338, 0.1, None),  # 10
        (36.4002, 4.8, (1.84666, 23.78)),
        (-38.2802, 0.9, None),
        (-25.9865, 1.0, (1.788, 47.38)),
        (250.1396, d14, None),
        (INF, 0.5, None),  # 15: stop
        (39.9769, 3.0, (1.603, 65.47)),
        (-39.9769, 0.1, None),
        (27.0291, 3.6, (1.497, 81.61)),
        (-30.9025, 1.0, (1.85026, 32.35)),
        (15022.6378, 3.0, None),  # 20
        (-47.6472, 0.1, (1.55389, 38.09)),
        (-54.8674, 1.0, (1.7725, 49.61)),
        (28.9153, 1.8, (1.80518, 25.43)),
        (77.8261, 2.6, None),
        (INF, d25, None),  # 25
        (74.7506, 4.4, (1.676974, 54.52)),
        (-32.8683, 0.6, None),
        (113.7229, 4.0, (1.48749, 70.24)),
        (-31.3823, 1.4, (1.834, 37.17)),
        (57.5744, 1.5, None),  # 30
        (-127.9425, 3.3, (1.5168, 64.12)),
        (-27.8519, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US20100220400A1/example-4")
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
