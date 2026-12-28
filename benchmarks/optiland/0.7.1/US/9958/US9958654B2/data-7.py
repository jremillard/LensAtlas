"""US9958654B2/data-7: zoom lens, 10 elements, 3.09 to 17.97 mm, f/1.78 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.09, 1.78, 27.02, 0.65, 7.98, 2.71, 2.6),
    2: (8.32, 1.85, 10.71, 5.31, 3.32, 1.73, 3.58),
    3: (17.97, 1.85, 5.01, 7.93, 0.7, 2.5, 2.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.33532e-03, -8.94428e-05, 1.33608e-05, -1.41087e-06),
    14: (0.0, 1.69663e-03, -6.03799e-05, 0.0, 0.0),
    17: (0.0, -5.66209e-04, 4.67397e-05, -2.10539e-05, 1.15405e-06),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (40.618, 0.6, (1.95906, 17.5)),  # 1
        (19.207, 2.56, (1.7725, 49.6)),
        (-64.962, 0.15, None),
        (9.419, 1.76, (1.7725, 49.6)),
        (15.871, d5, None),  # 5
        (22.381, 0.35, (1.91082, 35.3)),
        (4.385, 1.87, None),
        (-6.713, 0.3, (1.7725, 49.6)),
        (7.619, 0.58, None),
        (10.22, 0.93, (1.95906, 17.5)),  # 10
        (-78.242, d11, None),
        (INF, 0.0, None),  # 12: stop
        (4.247, 1.96, (1.76802, 49.2)),
        (-12.738, 0.15, None),
        (17.148, 0.35, (1.85478, 24.8)),  # 15
        (4.072, d16, None),
        (8.435, 1.97, (1.76802, 49.2)),
        (-5.401, 0.3, (1.95906, 17.5)),
        (-11.557, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-7")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
