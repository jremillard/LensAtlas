"""US8760771B2/example-2: zoom lens, 13 elements, 18.59 to 45 mm, f/3.59 to 5.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d10, d12, d14, d23, d25
    1: (18.59, 3.59, 36.31, 23.35, 3.02, 1.88, 4.27, 35.698088),
    2: (24.0, 4.06, 29.65, 15.6, 3.73, 1.16, 3.24, 42.76888),
    3: (45.0, 5.95, 16.89, 2.1, 3.73, 1.17, 1.3, 68.320329),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    24: (0.0, -2.73707e-05, -2.63537e-08, 1.01748e-09, -1.40793e-11, -1.53554e-22),
}  # fmt: skip


def rows(d10, d12, d14, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (57.445, 4.55, (1.60311, 60.6)),
        (219.037, 0.5, None),
        (36.443, 1.45, (1.83481, 42.7)),
        (14.175, 7.58, None),  # 5
        (-619.065, 1.2, (1.7725, 49.6)),
        (25.691, 3.98, None),
        (23.423, 4.9, (1.80518, 25.4)),
        (200.752, 1.1, (1.804, 46.6)),
        (41.851, d10, None),  # 10
        (-229.585, 1.73, (1.60311, 60.6)),
        (-34.65, d12, None),
        (-32.574, 0.7, (1.834, 37.2)),
        (-276.813, d14, None),
        (28.173, 3.13, (1.63854, 55.4)),  # 15
        (-53.605, 1.04, None),
        (INF, 3.3, None),  # 17: stop
        (22.851, 4.24, (1.60311, 60.6)),
        (-21.794, 0.75, (1.85026, 32.3)),
        (-162.935, 2.71, None),  # 20
        (-40.305, 0.7, (1.7495, 35.3)),
        (15.099, 1.99, (1.84666, 23.8)),
        (25.535, d23, None),
        (103.888, 3.69, (1.58313, 59.4)),
        (-22.955, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8760771B2/example-2")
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
