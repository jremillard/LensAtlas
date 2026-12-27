"""US8004772B2/table-59: zoom lens, 7 elements, 3.9 to 18.726 mm, f/2.8 to 6.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (3.8997, 2.802, 46.5205, 11.44, 1.2672, 3.6647, 1.025009),
    2: (10.4303, 5.33669, None, 2.9456, 11.9186, 1.118, 1.001391),
    3: (18.7259, 6.11778, None, 0.15, 21.1596, 1.4849, 1.010235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.18638e-04, -4.73036e-06, 3.76995e-08, 0.0),
    2: (-1.47866, 1.64875e-03, 1.0215e-05, -4.99629e-07, 2.42134e-08),
    5: (-0.449065, -9.97316e-05, 1.40893e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (121.774, 1.35, (1.883, 40.8)),  # 1
        (4.593, 1.669, None),
        (7.058, 1.6, (1.92287, 18.9)),
        (11.928, d4, None),
        (4.185, 2.0, (1.7725, 49.6)),  # 5
        (10.879, 0.5, (1.64769, 33.8)),
        (3.661, 0.48, None),
        (8.249, 0.5, (1.76183, 26.5)),
        (3.979, 2.0, (1.60311, 60.6)),
        (-10.518, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (45.651, 1.6, (1.60311, 60.6)),
        (-23.914, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-59")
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
