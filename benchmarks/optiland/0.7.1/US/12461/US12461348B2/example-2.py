"""US12461348B2/example-2: zoom lens, 16 elements, 9.2 to 17.9 mm, f/4.08 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d27
    1: (9.2, 4.08, 64.04, 24.0, 2.1, 4.14, 0.93),
    2: (16.04, 4.08, 53.45, 4.83, 3.01, 3.23, 13.41),
    3: (17.9, 4.12, 50.4, 2.21, 3.07, 3.17, 16.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.0512e-07, -2.5918e-08, 5.64585e-11, -6.28825e-14, 3.59492e-17, -8.73398e-21),
    2: (-0.850179, 6.50619e-06, -3.67327e-08, -4.18782e-11, 3.45919e-13, -5.82222e-16, 3.42039e-19),
    20: (0.0, 1.88217e-05, -1.07644e-07, -8.81979e-10, 3.51547e-12, 2.13797e-14, 0.0),
    26: (0.0, 1.99287e-04, -1.86752e-06, 9.76715e-09, -7.11283e-11, 4.0325e-13, 0.0),
    27: (0.0, 2.02967e-04, -1.31168e-06, 1.15301e-09, 2.03422e-11, -3.00629e-14, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (36.964, 2.0, (1.7645, 49.1)),  # 1
        (17.381, 12.97, None),
        (38.54, 1.0, (1.834, 37.2)),
        (17.838, 8.18, None),
        (35.542, 1.0, (1.497, 81.5)),  # 5
        (17.493, 9.44, None),
        (-32.408, 0.8, (1.43875, 94.7)),
        (29.388, 4.33, (1.883, 40.8)),
        (-153.902, d9, None),
        (INF, d10, None),  # 10: stop
        (60.063, 1.5, (1.77047, 29.7)),
        (4073.289, d12, None),
        (24.469, 0.5, (1.8081, 22.8)),
        (10.086, 6.29, (1.8061, 33.3)),
        (65.185, 0.67, None),  # 15
        (-92.079, 0.5, (2.001, 29.1)),
        (10.799, 3.89, (1.86966, 20)),
        (60.938, 0.1, None),
        (18.584, 4.65, (1.43875, 94.7)),
        (-29.965, 0.1, None),  # 20
        (16.998, 0.5, (2.0509, 26.9)),
        (11.071, 6.27, (1.43875, 94.7)),
        (-72.227, 4.03, None),
        (21.999, 0.9, (1.883, 40.8)),
        (16.878, 5.45, None),  # 25
        (-21.844, 1.2, (1.854, 40.4)),
        (-29.304, d27, None),
        (-242.542, 7.32, (1.497, 81.5)),
        (-31.336, 10.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461348B2/example-2")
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
