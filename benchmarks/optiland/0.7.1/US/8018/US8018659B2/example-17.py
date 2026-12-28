"""US8018659B2/example-17: zoom lens, 12 elements, 6.047 to 29.959 mm, f/3.93 to 4.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d17, d20
    1: (6.04738, 3.9288, 36.8, 0.60051, 9.46571, 5.22371, 4.17404),
    2: (13.53474, 4.241, 16.0, 5.3934, 4.67549, 3.31714, 6.08801),
    3: (29.95923, 4.8167, 7.2, 8.6799, 1.38634, 1.36251, 8.03548),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0342, -5.1096e-05, 3.9696e-08, -1.1548e-08),
    6: (0.2138, -8.0734e-05, -1.9246e-06, 0.0),
    7: (0.0411, 2.5206e-05, -3.6405e-07, 0.0),
    16: (0.1251, -2.2276e-04, -4.1935e-06, 1.3656e-07),
    18: (-0.0925, -3.2272e-04, 4.4236e-06, -2.4013e-07),
    23: (-0.1594, 8.6051e-06, -5.3997e-06, 2.9886e-08),
}  # fmt: skip


def rows(d7, d14, d17, d20):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (31.555, 1.0, (2.00069, 25.46)),  # 1
        (14.3812, 1.9, None),
        (INF, 9.5, (2.14352, 17.77)),
        (INF, 0.2, None),
        (13.384, 0.1, (1.63494, 23.22)),  # 5
        (9.5949, 2.8, (1.7432, 49.34)),
        (-33.9738, d7, None),
        (-110.3976, 0.5, (1.804, 46.57)),
        (13.9738, 0.4, None),
        (-42.2586, 0.5, (1.788, 47.37)),  # 10
        (21.6286, 0.4, None),
        (-14.6928, 0.5, (1.7725, 49.6)),
        (4.6945, 1.0, (1.8081, 22.76)),
        (16.5493, d14, None),
        (INF, 0.8, None),  # 15: stop
        (11.7378, 1.5, (1.51633, 64.14)),
        (-40.268, d17, None),
        (14.724, 2.2, (1.7432, 49.34)),
        (-6.4219, 0.5, (1.8081, 22.76)),
        (-12.4275, d20, None),  # 20
        (-86.9726, 0.6, (2.095, 29.4)),
        (8.153, 6.9787, None),
        (7.8706, 3.0, (1.5254, 56.25)),
        (-31.6596, 2.56393, None),
        (INF, 0.8, (1.51633, 64.14)),  # 25
        (INF, 0.7994, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-17")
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
