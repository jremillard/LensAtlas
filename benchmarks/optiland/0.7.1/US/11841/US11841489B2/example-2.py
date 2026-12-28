"""US11841489B2/example-2: zoom lens, 24 elements, 24.72 to 289.87 mm, f/3.6 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d30, d35, d38, d40, d42
    1: (24.72, 3.6, 39.53, 0.8, 33.8, 7.45, 1.7, 18.58, 1.72, 13.34),
    2: (69.39, 5.3, 17.32, 26.27, 18.89, 2.46, 1.2, 18.88, 4.03, 39.12),
    3: (289.87, 5.88, 4.27, 60.83, 1.5, 1.5, 1.2, 19.79, 22.71, 36.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.30413e-06, -2.34829e-10, -7.25877e-12, 3.62542e-14),
    34: (0.0, -2.52752e-05, -1.72796e-08, 0.0, 0.0),
    35: (0.0, 1.03432e-06, -1.72341e-08, -2.03279e-12, 0.0),
    39: (0.0, -8.73928e-06, 3.74509e-08, 0.0, 0.0),
    40: (0.0, -1.11329e-05, 5.14822e-08, -1.29169e-10, 2.27948e-13),
}  # fmt: skip


def rows(d7, d15, d30, d35, d38, d40, d42):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (199.405, 1.6, (1.90043, 37.4)),  # 1
        (75.771, 7.61, (1.43875, 94.7)),
        (2140.436, 0.15, None),
        (115.473, 4.66, (1.497, 81.5)),
        (1098.547, 0.15, None),  # 5
        (69.666, 7.1, (1.59522, 67.7)),
        (846.408, d7, None),
        (551.105, 1.0, (1.883, 40.8)),
        (20.523, 6.99, None),
        (-39.928, 0.8, (1.7725, 49.6)),  # 10
        (72.405, 0.4, None),
        (46.081, 4.8, (1.85478, 24.8)),
        (-43.915, 1.53, None),
        (-24.602, 1.0, (1.59282, 68.6)),
        (-125.843, d15, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (30.968, 4.13, (1.65412, 39.7)),
        (-217.058, 1.5, (1.59522, 67.7)),
        (-448.901, 3.35, None),
        (56.088, 3.24, (1.48749, 70.2)),  # 20
        (-67.751, 1.3, (1.95375, 32.3)),
        (141.265, 2.14, None),
        (226.016, 1.2, (2.0509, 26.9)),
        (32.84, 3.6, (1.48749, 70.2)),
        (-123.382, 0.15, None),  # 25
        (40.663, 3.54, (1.6727, 32.1)),
        (-78.743, 2.82, None),
        (-32.963, 1.5, (1.72825, 28.5)),
        (-25.296, 1.2, (1.804, 46.6)),
        (-351.179, d30, None),  # 30
        (29.318, 7.97, (1.497, 81.5)),
        (-35.576, 1.2, (2.0509, 26.9)),
        (-80.849, 0.15, None),
        (97.098, 5.81, (1.58313, 59.4)),
        (-31.216, d35, None),  # 35
        (74.951, 2.88, (1.85478, 24.8)),
        (-213.306, 1.0, (1.804, 46.5)),
        (23.473, d38, None),
        (-27.665, 1.2, (1.58313, 59.4)),
        (-341.237, d40, None),  # 40
        (104.931, 3.23, (1.72047, 34.7)),
        (-326.245, d42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11841489B2/example-2")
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
