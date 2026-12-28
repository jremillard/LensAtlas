"""US8456751B2/table-3: zoom lens, 14 elements, 8.05 to 15.07 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d10, d25, d27
    1: (8.05, 4.12, 87.5, 20.21, 0.19, 40.25),
    2: (11.84, 4.12, 87.5, 8.6, 2.37, 47.75),
    3: (15.07, 4.12, 87.5, 3.3, 4.25, 54.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -4.97134e-06, -6.72678e-09, -4.90505e-10, 9.41652e-12, -5.79006e-14),
}  # fmt: skip


def rows(d10, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.0, 2.5, (1.804, 46.6)),  # 1
        (17.284, 14.71, None),
        (147.251, 1.61, (1.59282, 68.6)),
        (21.509, 6.37, None),
        (-88.56, 1.36, (1.59282, 68.6)),  # 5
        (31.212, 0.15, None),
        (22.742, 7.41, (1.80518, 25.4)),
        (-99.973, 5.82, None),
        (-31.998, 1.2, (1.85135, 40.1)),
        (-900.0, d10, None),  # 10
        (INF, 1.46, None),
        (45.129, 1.59, (1.883, 40.8)),
        (-92.908, 1.85, None),
        (INF, 1.7, None),  # 14: stop
        (-18.989, 0.75, (1.883, 40.8)),  # 15
        (31.482, 3.6, (1.51823, 58.9)),
        (-19.695, 0.2, None),
        (205.131, 4.29, (1.48749, 70.2)),
        (-12.187, 0.8, (1.883, 40.8)),
        (-26.863, 0.2, None),  # 20
        (490.055, 3.3, (1.5927, 35.3)),
        (-21.668, 0.35, None),
        (INF, 0.93, (1.834, 37.2)),
        (28.2, 4.77, (1.497, 81.5)),
        (-31.469, d25, None),  # 25
        (INF, 1.49, (1.48749, 70.2)),
        (-111.396, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456751B2/table-3")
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
