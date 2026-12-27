"""US11079577B2/example-6: zoom lens, 13 elements, 22.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d18, d20, d22
    1: (22.7, 2.92, 45.65, 64.909, 2.2, 22.896, 8.047, 6.853, 14.189234),
    2: (50.0, 2.92, None, 10.197, 12.573, 13.304, 19.43, 11.181, 20.409587),
    3: (67.9, 2.92, None, 2.263, 28.831, 11.893, 19.884, 8.344, 24.73325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 3.40299e-06, 1.78453e-09, -2.01869e-13, 1.07948e-15, 2.7451e-19),
    20: (0.0, 8.80591e-06, -1.07404e-09, 1.74456e-11, -2.66494e-14, 0.0),
    21: (0.0, 6.66893e-06, -5.20154e-09, 5.00802e-12, -7.75803e-15, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (259.2015, 2.9, (1.74389, 49.53)),  # 1
        (30.9799, 13.41, None),
        (1201.6909, 2.1, (1.59349, 66.99)),
        (36.4155, 6.936, (2.001, 29.14)),
        (81.5436, d5, None),  # 5
        (124.3745, 6.555, (1.804, 46.6)),
        (-55.7538, 1.5, (1.72825, 28.38)),
        (-633.0468, 1.0, None),
        (44.9659, 1.5, (1.85, 27.03)),
        (27.3358, 10.99, (1.59319, 67.9)),  # 10
        (-89.5168, d11, None),
        (INF, 2.562, None),  # 12: stop
        (-58.2664, 1.3, (1.68893, 31.16)),
        (20.8969, 4.742, (1.80809, 22.74)),
        (201.5296, d15, None),  # 15
        (52.2605, 6.9, (1.48749, 70.31)),
        (-26.1209, 1.3, (1.69895, 30.13)),
        (-72.754, d18, None),
        (130.0, 4.2, (1.58913, 61.15)),
        (-100.4826, d20, None),  # 20
        (-44.363, 1.5, (1.58913, 61.15)),
        (-412.9422, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11079577B2/example-6")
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
