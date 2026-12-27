"""US11079577B2/example-1: zoom lens, 14 elements, 22.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d17, d20, d22, d24
    1: (22.7, 2.92, 45.55, 63.985, 1.0, 1.9, 20.431, 8.701, 7.699, 11.754998),
    2: (50.0, 2.92, None, 10.998, 1.763, 12.973, 12.752, 16.48, 9.815, 20.188188),
    3: (67.9, 2.92, None, 3.1, 1.0, 26.707, 12.052, 16.78, 6.069, 25.262706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 2.97162e-06, 1.6251e-09, 2.42658e-13, 4.56491e-16, 8.0265e-19),
    22: (0.0, 8.43912e-06, 6.6889e-10, 1.69267e-11, -5.36609e-14, 0.0),
    23: (0.0, 8.13845e-06, -4.05875e-09, 1.66491e-11, -5.84964e-14, 0.0),
}  # fmt: skip


def rows(d5, d8, d11, d17, d20, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (270.0, 2.9, (1.74389, 49.53)),  # 1
        (33.2562, 13.215, None),
        (-1900.2102, 2.1, (1.59349, 67)),
        (35.8236, 7.7, (2.001, 29.12)),
        (79.6938, d5, None),  # 5
        (271.3181, 7.4, (1.83481, 42.73)),
        (-36.9149, 1.5, (1.7552, 27.57)),
        (-164.0, d8, None),
        (39.7511, 1.5, (1.85, 27.03)),
        (25.6246, 10.8, (1.59319, 67.9)),  # 10
        (-134.6401, d11, None),
        (INF, 2.35, None),  # 12: stop
        (-65.9523, 1.3, (1.801, 34.92)),
        (18.5797, 4.7, (1.90366, 31.27)),
        (51.6074, 0.919, None),  # 15
        (45.9293, 2.5, (1.94595, 17.98)),
        (120.0, d17, None),
        (47.535, 7.1, (1.48749, 70.31)),
        (-24.2409, 1.3, (1.69895, 30.13)),
        (-74.7188, d20, None),  # 20
        (113.0, 4.2, (1.58913, 61.15)),
        (-108.0, d22, None),
        (-30.5616, 1.5, (1.58913, 61.15)),
        (-81.9388, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11079577B2/example-1")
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
