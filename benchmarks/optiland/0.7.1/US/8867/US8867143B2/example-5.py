"""US8867143B2/example-5: zoom lens, 19 elements, 24.7 to 60.07 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d13, d16, d23, d28, d33, d36
    1: (24.7, 4.12, 41.22, 1.21, 30.35, 0.5, 3.35, 14.34, 1.28, 38.28),
    2: (39.95, 4.12, 28.44, 18.54, 10.99, 2.19, 4.02, 12.17, 2.78, 48.44),
    3: (60.07, 4.12, 19.81, 31.16, 0.46, 0.98, 4.06, 11.52, 3.45, 62.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.59711e-06, -5.83894e-10, 1.29909e-12, 1.5423e-14),
    36: (0.0, 1.43261e-06, -2.41409e-08, 2.48719e-10, -1.00577e-12),
}  # fmt: skip


def rows(d5, d13, d16, d23, d28, d33, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (6701.597, 1.8, (1.85026, 32.3)),  # 1
        (58.356, 9.0, (1.7495, 35.3)),
        (333.062, 0.15, None),
        (54.018, 8.0, (1.51742, 52.4)),
        (404.569, d5, None),  # 5
        (52.391, 1.3, (1.72903, 54)),
        (15.176, 12.83, None),
        (-34.144, 1.0, (1.6968, 55.5)),
        (44.099, 0.15, None),
        (34.239, 6.1, (1.71736, 29.5)),  # 10
        (-37.536, 1.5, None),
        (-25.658, 1.2, (1.80809, 22.8)),
        (-35.12, d13, None),
        (INF, 1.0, None),
        (143.496, 3.0, (1.43875, 94.9)),  # 15
        (-44.691, d16, None),
        (INF, 0.5, None),  # 17: stop
        (243.24, 1.35, (2.00069, 25.5)),
        (25.817, 0.71, None),
        (31.104, 3.96, (1.72047, 34.7)),  # 20
        (-72.399, 0.15, None),
        (27.381, 2.5, (1.497, 81.5)),
        (58.874, d23, None),
        (-70.714, 1.23, (1.62041, 60.3)),
        (310.123, 1.56, None),  # 25
        (-57.828, 1.5, (1.883, 40.8)),
        (69.622, 4.53, (1.72825, 28.5)),
        (-35.007, d28, None),
        (91.609, 5.0, (1.497, 81.5)),
        (-32.703, 0.5, None),  # 30
        (55.515, 5.8, (1.59282, 68.6)),
        (-27.961, 1.14, (1.80518, 25.4)),
        (-1453.64, d33, None),
        (66.8, 5.38, (1.76182, 26.5)),
        (-22.815, 1.5, (1.834, 37.2)),  # 35
        (25.96, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8867143B2/example-5")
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
