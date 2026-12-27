"""US11079577B2/example-3: zoom lens, 15 elements, 22.7 to 67.9 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d17, d20, d22, d26
    1: (22.7, 2.92, 45.13, 59.091, 13.328, 2.5, 9.032, 12.353, 2.147, 16.687769),
    2: (50.0, 2.92, None, 10.83, 1.0, 14.191, 7.248, 19.355, 3.969, 28.180537),
    3: (67.9, 2.92, None, 2.0, 1.0, 22.877, 2.0, 19.924, 2.006, 36.331681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 2.64488e-06, 7.93387e-10, -2.18796e-13, 2.18394e-15, -6.349e-19),
    3: (0.0, -2.63676e-07, -4.45738e-10, 9.6101e-13, -3.72624e-16, 0.0),
    23: (0.0, -2.62769e-07, 7.24281e-10, -9.63646e-13, -6.01683e-15, 0.0),
    26: (0.0, 5.86678e-07, 1.11104e-09, 1.08716e-11, -2.0506e-14, 0.0),
}  # fmt: skip


def rows(d5, d8, d11, d17, d20, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (200.0, 2.9, (1.74389, 49.53)),  # 1
        (29.9416, 15.494, None),
        (-200.8674, 2.1, (1.69343, 53.3)),
        (44.6733, 7.746, (1.85, 27.03)),
        (318.4789, d5, None),  # 5
        (108.1956, 5.825, (1.804, 46.6)),
        (-62.4397, 1.5, (1.84666, 23.8)),
        (-135.1571, d8, None),
        (39.6194, 1.5, (1.84666, 23.8)),
        (27.1969, 9.538, (1.603, 65.44)),  # 10
        (-223.7185, d11, None),
        (INF, 2.115, None),  # 12: stop
        (-77.7324, 1.3, (1.83481, 42.73)),
        (186.4173, 1.924, None),
        (-51.8167, 1.3, (1.801, 34.92)),  # 15
        (27.463, 5.44, (1.80809, 22.74)),
        (-78.0293, d17, None),
        (273.2433, 1.5, (1.95, 29.37)),
        (29.671, 6.516, (1.59319, 67.9)),
        (-41.4738, d20, None),  # 20
        (39.0977, 6.5, (1.48749, 70.31)),
        (-208.2456, d22, None),
        (-736.4795, 8.5, (1.55332, 71.67)),
        (-42.9142, 6.153, None),
        (-34.6367, 1.5, (1.67798, 54.89)),  # 25
        (147.0962, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11079577B2/example-3")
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
