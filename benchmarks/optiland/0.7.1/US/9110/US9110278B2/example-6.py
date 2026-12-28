"""US9110278B2/example-6: zoom lens, 15 elements, 11.6 to 23.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d14, d29
    1: (11.6, 4.1, 61.8, 36.86, 4.61, 38.821285),
    2: (18.0, 4.1, 50.24, 12.29, 5.92, 51.665138),
    3: (23.3, 4.1, 42.88, 2.0, 6.48, 62.539898),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.10736e-05, -1.00765e-08, 7.30781e-12, -3.08767e-15, 6.00371e-19, 0.0),
    2: (0.0, 8.11195e-06, 1.14304e-09, -7.95403e-12, 1.10372e-14, -9.76761e-18, 0.0),
    4: (-1.63178, 1.57587e-05, -2.60985e-08, 2.07183e-10, -5.91105e-13, 9.30911e-16, -7.14368e-20),
    29: (13.5957, 1.95159e-05, 2.55356e-08, -1.78625e-10, 8.89323e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d10, d14, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (188.441, 3.5, (1.72, 50.2)),  # 1
        (34.503, 25.0, None),
        (221.461, 2.8, (1.854, 40.4)),
        (26.189, 6.37, None),
        (133.252, 2.0, (1.59522, 67.7)),  # 5
        (27.948, 6.65, None),
        (-75.735, 1.7, (1.59522, 67.7)),
        (46.632, 2.18, None),
        (47.302, 6.77, (1.883, 40.8)),
        (-74.588, d10, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (24.601, 1.0, (1.91082, 35.3)),
        (13.97, 5.76, (1.64769, 33.8)),
        (229.511, d14, None),
        (42.848, 4.93, (1.51742, 52.4)),  # 15
        (-26.067, 0.28, None),
        (-29.518, 0.9, (1.883, 40.8)),
        (75.113, 0.15, None),
        (31.599, 3.49, (1.51823, 58.9)),
        (-601.994, 1.5, None),  # 20
        (INF, 0.0, None),
        (68.287, 0.9, (1.83481, 42.7)),
        (13.73, 4.52, (1.497, 81.5)),
        (67.404, 0.15, None),
        (21.859, 6.35, (1.497, 81.5)),  # 25
        (-22.27, 0.15, None),
        (-52.813, 0.9, (1.7725, 49.6)),
        (14.484, 6.32, (1.58313, 59.4)),
        (-78.136, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9110278B2/example-6")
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
