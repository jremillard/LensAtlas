"""US11079577B2/example-2: zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d17, d20, d24, d26
    1: (22.7, 2.92, 45.06, 64.992, 7.938, 2.5, 8.103, 2.0, 12.267, 16.687353),
    2: (50.0, 2.92, None, 11.651, 1.0, 9.805, 6.811, 4.908, 22.329, 24.961705),
    3: (67.9, 2.92, None, 2.111, 1.0, 17.785, 2.0, 2.763, 34.572, 25.254886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.47464e-06, 2.06289e-09, -2.87066e-12, 6.84678e-15, -3.0513e-18),
    3: (0.0, -3.34275e-07, -6.53686e-10, 1.41918e-12, -6.87012e-16, 0.0),
    20: (0.0, 3.21231e-06, -2.72101e-08, 1.74184e-10, -4.74606e-13, 0.0),
    21: (0.0, 4.04674e-06, -1.32981e-08, 1.27233e-10, -1.86784e-13, 0.0),
}  # fmt: skip


def rows(d5, d8, d11, d17, d20, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (199.9946, 2.9, (1.74389, 49.53)),  # 1
        (27.7434, 15.922, None),
        (-285.3676, 2.1, (1.67798, 54.89)),
        (50.5985, 6.605, (2.001, 29.14)),
        (262.085, d5, None),  # 5
        (93.3673, 4.795, (1.83481, 42.73)),
        (-123.3006, 1.5, (1.80518, 25.45)),
        (-254.1381, d8, None),
        (40.5927, 1.5, (1.79504, 28.69)),
        (25.0002, 10.749, (1.603, 65.44)),  # 10
        (-105.9135, d11, None),
        (INF, 2.54, None),  # 12: stop
        (-52.6667, 1.3, (1.85026, 32.35)),
        (33.3539, 4.586, None),
        (37.2026, 1.3, (1.7495, 35.25)),  # 15
        (25.381, 5.571, (1.80809, 22.74)),
        (-234.967, d17, None),
        (62.4943, 1.3, (1.80518, 25.45)),
        (18.1697, 8.2, (1.55332, 71.68)),
        (-42.1612, d20, None),  # 20
        (-6257.4714, 3.6, (1.80301, 25.53)),
        (-49.3227, 1.875, None),
        (-33.3339, 1.2, (1.72825, 28.38)),
        (70.6726, d24, None),
        (47.6911, 7.458, (1.902, 25.26)),  # 25
        (110.0504, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11079577B2/example-2")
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
