"""US10606047B2/example-10: zoom lens, 19 elements, 16.4 to 34 mm, f/2.86 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d8, d16, d26, d34
    1: (16.4, 2.86, 53.9, 25.6, 3.0, 12.0, 28.48),
    2: (23.5, 2.87, None, 11.684, 11.142, 6.756, 35.847),
    3: (34.0, 2.87, None, 2.0, 15.251, 1.2, 51.082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.98429e-06, -2.63184e-09, -4.14768e-12, 7.4436e-15),
    2: (-1.0, 1.01727e-05, -3.85488e-09, 9.89275e-11, -3.32301e-13),
    3: (0.0, -2.57886e-06, 7.52581e-10, 3.57367e-11, -1.88585e-13),
    24: (0.0, -1.77103e-06, 3.37823e-10, 8.8276e-12, -1.5834e-14),
    34: (0.0, 1.50115e-05, 7.78737e-09, 7.83699e-12, 3.12873e-14),
}  # fmt: skip


def rows(d8, d16, d26, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (129.36523, 3.0, (1.7669, 46.9)),  # 1
        (16.79076, 12.08, None),
        (-168.11497, 1.7, (1.7669, 46.9)),
        (102.22883, 2.549, None),
        (-153.79234, 1.7, (1.497, 81.7)),  # 5
        (54.95054, 1.2, None),
        (49.28856, 5.114, (1.7552, 27.6)),
        (-214.2926, d8, None),
        (48.24357, 3.936, (1.64769, 33.7)),
        (-231.49667, 0.1, None),  # 10
        (54.48877, 1.0, (1.84666, 23.8)),
        (20.36996, 4.835, (1.60342, 38)),
        (71.07354, 5.713, None),
        (50.70089, 6.202, (1.497, 81.7)),
        (-35.23054, 1.4, (1.84666, 23.8)),  # 15
        (-52.85379, d16, None),
        (INF, 3.263, None),  # 17: stop
        (-42.64729, 1.3, (1.90366, 31.3)),
        (144.8777, 0.1, None),
        (79.01871, 3.987, (1.84666, 23.8)),  # 20
        (-53.45918, 2.0, None),
        (-59.87966, 1.3, (1.804, 46.6)),
        (32.0579, 3.858, (1.80518, 25.4)),
        (262.22395, 1.0, None),
        (305.22046, 1.2, (1.84666, 23.8)),  # 25
        (142.86447, d26, None),
        (32.2908, 7.434, (1.497, 81.7)),
        (-47.77121, 0.1, None),
        (46.0206, 8.089, (1.497, 81.7)),
        (-28.0, 1.5, (1.7495, 35.2)),  # 30
        (155.18418, 0.5, None),
        (64.16805, 6.127, (1.497, 81.7)),
        (-60.0, 2.0, (1.8061, 41)),
        (683.11096, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10606047B2/example-10")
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
