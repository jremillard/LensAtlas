"""US8760771B2/example-6: zoom lens, 15 elements, 18.62 to 130.47 mm, f/3.46 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d26, d28
    1: (18.62, 3.46, 36.27, 0.9, 24.23, 2.88, 9.67, 4.18, 35.646324),
    2: (51.01, 4.8, 14.99, 20.86, 1.5, 4.92, 10.35, 1.83, 56.377888),
    3: (130.47, 5.88, 5.98, 40.26, 1.5, 10.03, 1.05, 1.5, 72.627954),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, -2.82069e-05, -2.08522e-08, 3.41633e-10, -1.37913e-11, 1.14524e-13),
}  # fmt: skip


def rows(d6, d13, d15, d17, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (111.688, 2.0, (1.84666, 23.8)),
        (54.774, 7.45, (1.497, 81.5)),
        (12582.119, 0.15, None),
        (50.826, 6.2, (1.66672, 48.3)),  # 5
        (252.499, d6, None),
        (147.037, 1.45, (1.91082, 35.3)),
        (15.764, 7.3, None),
        (-49.119, 1.2, (1.7725, 49.6)),
        (55.922, 0.2, None),  # 10
        (31.138, 6.76, (1.84666, 23.8)),
        (-34.147, 1.1, (1.7725, 49.6)),
        (158.89, d13, None),
        (99.573, 1.94, (1.78472, 25.7)),
        (-60.62, d15, None),  # 15
        (-35.79, 0.7, (1.90366, 31.3)),
        (-1633.629, d17, None),
        (23.157, 3.96, (1.60311, 60.6)),
        (-59.55, 1.3, None),
        (INF, 3.42, None),  # 20: stop
        (27.323, 4.96, (1.60311, 60.6)),
        (-19.541, 0.75, (1.84666, 23.8)),
        (137.525, 3.12, None),
        (-32.099, 0.7, (1.8, 29.8)),
        (11.916, 2.77, (1.84666, 23.8)),  # 25
        (46.42, d26, None),
        (68.211, 3.84, (1.68893, 31.1)),
        (-31.654, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8760771B2/example-6")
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
