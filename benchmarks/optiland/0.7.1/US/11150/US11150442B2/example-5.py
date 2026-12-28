"""US11150442B2/example-5: zoom lens, 14 elements, 8.984 to 131.423 mm, f/3.41 to 6.59. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d21, d25, d30
    1: (8.9844, 3.40823, 41.294, 0.7399, 23.5048, 1.992, 7.7784, 5.5562, -0.1287),
    2: (34.2679, 4.75138, 12.9652, 17.5265, 7.3413, 6.9485, 17.9238, 3.5193, -0.12147),
    3: (131.4231, 6.59169, 3.463, 37.7219, 1.0629, 4.5764, 34.8204, 1.2708, -0.14851),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -2.57973e-06, 8.91866e-07, -1.00448e-08, 3.23802e-11),
    7: (-0.658868, 5.38049e-05, 4.76256e-07, 4.24774e-08, -4.18304e-10),
    8: (0.0, 1.46413e-06, -8.88943e-09, 7.8485e-10, 1.50188e-11),
    9: (0.0, -5.79102e-07, 2.38073e-08, 4.92385e-11, 4.25699e-12),
    13: (0.0, 1.54376e-04, 2.16123e-06, -3.89984e-08, 1.21062e-09),
    14: (0.0, 1.9755e-04, 1.58748e-06, -6.77439e-08, 1.24389e-09),
    19: (0.0, 3.08457e-04, 5.04205e-06, 6.65733e-08, 3.4995e-09),
    20: (0.0, -5.9938e-04, 3.36483e-05, -9.27782e-07, 1.07208e-08),
    21: (0.0, -6.79673e-04, 3.74781e-05, -1.11626e-06, 1.50347e-08),
    22: (0.0, -3.08934e-04, -2.94552e-06, 4.39659e-08, 3.43312e-11),
    23: (-0.303213, -7.62421e-05, -1.36649e-06, 1.12243e-08, 1.43283e-10),
    24: (0.0, 8.21707e-07, 7.15237e-09, 4.27519e-12, -2.13766e-13),
    25: (0.0, -5.92655e-07, 1.61997e-09, 9.03453e-11, 1.39774e-12),
    26: (0.0, 1.09675e-03, -8.07165e-06, 6.71826e-08, -3.1678e-10),
    27: (0.0, 3.6617e-04, -4.75661e-07, 1.76137e-08, -3.78046e-10),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (99.2822, 0.7508, (1.90366, 31.3)),  # 1
        (43.7447, 3.446, (1.59282, 68.6)),
        (-274.9377, 0.15, None),
        (38.2776, 2.531, (1.59201, 67)),
        (157.9819, d5, None),  # 5
        (-741.6346, 0.7467, (1.8208, 42.7)),
        (10.5576, 4.7797, None),
        (-17.6573, 0.511, (1.80139, 45.4)),
        (62.7342, 0.1788, None),
        (33.4323, 1.8576, (1.94595, 18)),  # 10
        (-57.5474, d11, None),
        (INF, 1.0, None),  # 12: stop
        (12.8479, 1.7231, (1.85343, 40.5)),
        (29.1943, 0.25, None),
        (8.1131, 3.0892, (1.497, 81.6)),  # 15
        (-34.7858, 0.5023, (1.8061, 33.3)),
        (9.7894, 0.8867, None),
        (14.7988, 1.7562, (1.55332, 71.7)),
        (-22.8152, d19, None),
        (25.7986, 0.6208, (1.7701, 49.8)),  # 20
        (10.8719, d21, None),
        (-31.2383, 1.6036, (1.5338, 55.6)),
        (-14.2628, 0.3221, None),
        (-36.0811, 3.0869, (1.5176, 63.5)),
        (-14.2903, d25, None),  # 25
        (-10.3136, 1.1975, (1.5338, 55.6)),
        (-20.7333, 0.15, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, 2.18, None),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150442B2/example-5")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
