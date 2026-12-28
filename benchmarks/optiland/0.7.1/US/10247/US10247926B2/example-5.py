"""US10247926B2/example-5: zoom lens, 16 elements, 11.33 to 23.28 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d12, d13, d14, d20, d29
    1: (11.33, 4.12, 62.36, 26.65, 9.51, 1.68, 3.6, 39.87),
    2: (17.31, 4.12, 51.33, 7.99, 6.65, 1.5, 3.77, 52.66),
    3: (23.28, 4.12, 42.9, 0.46, 3.79, 1.33, 3.95, 65.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.97453e-06, -2.37157e-09, 9.73394e-13, 5.48083e-16, -5.93036e-19),
    4: (-2.84288, 3.47741e-05, -5.87416e-08, 1.5994e-11, 1.01888e-14, 0.0),
    6: (0.0, 1.107e-05, 1.28647e-09, 1.56313e-10, -5.47642e-13, 8.66625e-16),
    29: (0.0, 1.99813e-05, 3.27109e-08, 2.4e-11, -1.17564e-13, 6.20995e-15),
}  # fmt: skip


def rows(d12, d13, d14, d20, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (87.603, 3.1, (1.7725, 49.6)),  # 1
        (33.217, 10.79, None),
        (42.81, 3.2, (1.58443, 59.38)),
        (19.626, 11.01, None),
        (97.682, 2.6, (1.85, 40.3)),  # 5
        (47.194, 4.86, None),
        (104.629, 1.3, (1.59522, 67.74)),
        (23.066, 8.57, None),
        (-59.509, 1.15, (1.43875, 94.93)),
        (61.223, 1.37, None),  # 10
        (40.311, 6.4, (1.67542, 34.82)),
        (-108.552, d12, None),
        (INF, d13, None),
        (INF, d14, None),  # 14: stop
        (21.129, 1.1, (2.001, 29.13)),  # 15
        (15.857, 7.38, (1.57501, 41.5)),
        (-34.246, 2.04, None),
        (-26.178, 0.9, (1.91082, 35.25)),
        (66.959, 2.28, (1.80518, 25.42)),
        (-88.6, d20, None),  # 20
        (29.229, 0.95, (1.883, 40.76)),
        (14.163, 6.33, (1.51742, 52.43)),
        (-97.098, 0.95, (1.83481, 42.71)),
        (118.211, 0.15, None),
        (22.677, 6.42, (1.497, 81.54)),  # 25
        (-27.39, 0.2, None),
        (-192.943, 1.1, (1.883, 40.76)),
        (16.497, 7.0, (1.58313, 59.38)),
        (-89.286, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10247926B2/example-5")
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
