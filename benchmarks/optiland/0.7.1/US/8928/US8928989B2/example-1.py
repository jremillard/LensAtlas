"""US8928989B2/example-1: zoom lens, 13 elements, 4.43 to 41.71 mm, f/3.11 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (4.43, 3.11, 36.96, 0.5, 4.75, 12.8, 0.91, 5.56, 7.65, 0.510592),
    2: (16.29, 4.91, 13.38, 10.31, 0.94, 5.24, 8.47, 10.03, 3.18, 0.507309),
    3: (41.71, 6.07, 5.31, 17.16, 0.93, 0.32, 13.39, 10.79, 2.43, 0.511059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.08503e-04, -6.19351e-06, 2.36397e-07, -1.20711e-08),
    16: (-0.471075, -5.10203e-05, 1.185e-07, -1.31444e-08, 0.0),
    17: (-18.7937, 3.60355e-05, 0.0, 0.0, 0.0),
    26: (0.0, -9.54239e-05, -9.58971e-07, 8.96786e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (29.442, 1.1, (1.84666, 23.9)),  # 1
        (18.14, 4.0, (1.48749, 70.2)),
        (58.222, 0.1, None),
        (21.74, 2.8, (1.7725, 49.6)),
        (88.35, d5, None),  # 5
        (88.743, 1.05, (1.84954, 40.1)),
        (5.649, 3.78, None),
        (-11.341, 0.6, (1.883, 40.8)),
        (24.462, 0.16, None),
        (17.486, 2.35, (1.92286, 18.9)),  # 10
        (-23.1, d11, None),
        (INF, 8.0, (1.834, 37.2)),
        (INF, 0.68, None),
        (-24.294, 0.6, (1.7725, 49.6)),
        (-41.535, d15, None),  # 15
        (8.978, 2.0, (1.55332, 71.7)),
        (-32.298, 1.02, None),
        (INF, 1.02, None),  # 18: stop
        (11.955, 0.6, (1.84666, 23.9)),
        (7.462, 1.33, None),  # 20
        (14.272, 2.7, (1.48749, 70.2)),
        (-7.881, 0.61, (1.883, 40.8)),
        (-12.552, d23, None),
        (-46.317, 0.7, (1.60311, 60.6)),
        (11.13, d25, None),  # 25
        (12.732, 3.35, (1.48749, 70.2)),
        (-14.944, d27, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928989B2/example-1")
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
