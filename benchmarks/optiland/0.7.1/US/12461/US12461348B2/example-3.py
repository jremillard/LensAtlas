"""US12461348B2/example-3: zoom lens, 17 elements, 11.3 to 23.9 mm, f/4.08 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d11, d13, d28, d30
    1: (11.3, 4.08, 59.29, 24.0, 2.1, 3.77, 1.36, 14.54),
    2: (16.61, 4.08, 52.49, 10.61, 2.3, 3.57, 12.39, 12.8),
    3: (23.9, 4.12, 42.15, 2.2, 2.09, 3.78, 26.7, 10.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -5.58771e-07, -1.77995e-08, 4.41109e-11, -6.23317e-14, 4.47696e-17, -1.40227e-20),
    2: (-0.815972, 8.81718e-06, -1.49702e-08, -1.54936e-11, 2.29531e-13, -5.29361e-16, 3.75849e-19),
    21: (0.0, 1.8512e-05, -1.09055e-07, 4.00606e-10, -1.62869e-11, 9.72903e-14, 0.0),
    27: (0.0, 3.73139e-05, -5.43373e-07, 2.13025e-09, -2.5723e-11, 1.92965e-13, 0.0),
    28: (0.0, 5.0775e-05, -4.0062e-07, 1.66532e-10, 4.59683e-12, 8.96637e-15, 0.0),
}  # fmt: skip


def rows(d10, d11, d13, d28, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (34.54, 2.0, (1.7645, 49.1)),  # 1
        (17.538, 12.0, None),
        (27.845, 1.0, (2.0509, 26.9)),
        (17.335, 12.15, None),
        (-102.534, 1.0, (1.497, 81.5)),  # 5
        (24.557, 4.63, None),
        (-163.874, 1.4, (1.834, 37.2)),
        (-79.091, 0.8, (1.43875, 94.7)),
        (23.675, 5.93, (1.883, 40.8)),
        (685.207, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (73.782, 1.5, (1.85025, 30.1)),
        (-353.985, d13, None),
        (22.242, 0.5, (1.963, 24.1)),
        (10.175, 6.3, (1.883, 40.8)),  # 15
        (40.767, 0.92, None),
        (-465.076, 0.5, (1.91082, 35.2)),
        (10.734, 4.46, (1.86966, 20)),
        (30.913, 0.1, None),
        (17.32, 4.7, (1.43875, 94.7)),  # 20
        (-61.628, 0.1, None),
        (17.378, 0.5, (2.0509, 26.9)),
        (11.257, 7.57, (1.43875, 94.7)),
        (-32.482, 1.49, None),
        (27.69, 0.9, (1.883, 40.8)),  # 25
        (20.124, 5.98, None),
        (-29.24, 1.2, (1.854, 40.4)),
        (-43.741, d28, None),
        (-130.532, 6.39, (1.497, 81.5)),
        (-34.115, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461348B2/example-3")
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
