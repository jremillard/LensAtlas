"""US8004772B2/table-144: zoom lens, 7 elements, 4.839 to 24.708 mm, f/2.88 to 6.65. Optiland
0.7.1.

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
    1: (4.8387, 2.88073, 38.8209, 11.44, 0.9838, 4.6478, 1.063253),
    2: (10.409, 4.54052, None, 3.4674, 6.4142, 5.4791, 1.069531),
    3: (24.7076, 6.64735, None, 0.15, 25.129, 1.7725, 0.974792),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.22213e-04, -5.8078e-06, 5.15896e-08, 0.0),
    2: (-1.5152, 1.64681e-03, 1.57014e-05, -4.00394e-07, 1.75249e-08),
    5: (-0.440198, 1.03406e-06, 1.84751e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (38.988, 1.35, (1.883, 40.8)),  # 1
        (4.844, 1.425, None),
        (6.476, 1.6, (1.92287, 18.9)),
        (9.526, d4, None),
        (4.208, 2.0, (1.78129, 58)),  # 5
        (9.08, 0.5, (1.64147, 23.9)),
        (3.673, 0.48, None),
        (8.429, 0.5, (1.75881, 27.4)),
        (4.046, 2.0, (1.60469, 40.7)),
        (-12.41, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (110.981, 1.6, (1.60311, 60.6)),
        (-22.556, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-144")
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
