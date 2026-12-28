"""US11137583B2/example-4: zoom lens, 9 elements, 24.7 to 68 mm, f/3.65 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (24.7, 3.65, 37.42, 54.99, 1.04, 9.8, 27.45),
    2: (42.24, 5.6, 26.43, 19.93, 3.67, 14.67, 31.48),
    3: (68.0, 5.8, 17.65, 1.68, 5.37, 17.11, 47.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.11604e-05, 3.92586e-08, -4.74596e-11, 2.79045e-14, -6.76729e-17),
    4: (0.0, -1.58549e-05, 4.02828e-08, -7.80026e-11, 7.50653e-14, -1.50788e-16),
    12: (0.0, 5.75528e-05, 3.40033e-08, -3.37062e-09, 6.91212e-11, -5.58378e-13),
    17: (0.0, -2.53825e-05, 1.89925e-07, -1.11554e-09, 6.95886e-12, -1.47603e-14),
    18: (0.0, -2.86938e-05, 1.42511e-07, -8.00607e-10, 4.50593e-12, -7.89411e-15),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (112.989, 1.76, (1.51633, 64.1)),  # 1
        (21.052, 16.19, None),
        (-183.246, 2.0, (1.52996, 55.8)),
        (82.014, 0.15, None),
        (63.524, 3.15, (1.92119, 24)),  # 5
        (132.98, d6, None),
        (INF, 2.81, None),  # 7: stop
        (19.087, 2.44, (1.618, 63.4)),
        (44.966, 6.09, None),
        (14.328, 1.1, (1.90043, 37.4)),  # 10
        (9.867, 8.2, (1.4971, 81.6)),
        (193.67, d12, None),
        (89.175, 0.7, (1.67003, 47.2)),
        (18.211, 1.3, None),
        (INF, d15, None),  # 15
        (INF, 3.29, None),
        (-430.822, 3.0, (1.52996, 55.8)),
        (-154.517, 0.27, None),
        (-131.167, 3.97, (1.6968, 55.5)),
        (-60.117, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11137583B2/example-4")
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
