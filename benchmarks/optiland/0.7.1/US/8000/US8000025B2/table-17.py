"""US8000025B2/table-17: zoom lens, 10 elements, 4.3 to 47.403 mm, f/3.31 to 4.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d17, d19, d21
    1: (4.2999, 3.3104, 41.525, 0.305, 15.6017, 4.8012, 3.5048, 0.871397),
    2: (13.8718, 4.20958, None, 9.1454, 5.0041, 3.7877, 8.6189, 0.886372),
    3: (47.4034, 4.99163, None, 18.3495, 1.24, 12.7923, 2.8954, 0.870061),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -6.98798e-04, -3.07231e-05, 4.14892e-05, -7.1936e-06, 8.33698e-08, 1.67474e-07, -1.49651e-08),
    15: (0.0, 1.02954e-03, 2.16803e-04, -3.21361e-05, 3.94649e-06, 2.58926e-07, -6.31197e-09, -3.45461e-09),
    18: (0.0, -2.31301e-04, -3.30169e-05, -5.02139e-06, 7.52561e-07, -5.25403e-08, 2.01872e-09, -4.40237e-11),
    19: (0.0, -5.07083e-04, 2.66686e-05, -1.42819e-05, 1.13449e-06, -2.14192e-08, -1.36032e-09, 4.60748e-11),
}  # fmt: skip


def rows(d6, d12, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (30.821, 0.75, (1.84666, 23.8)),  # 1
        (19.802, 0.01, (1.56732, 42.8)),
        (19.802, 2.841, (1.497, 81.6)),
        (132.379, 0.15, None),
        (19.708, 2.19, (1.72916, 54.7)),  # 5
        (63.771, d6, None),
        (46.496, 0.4, (1.883, 40.8)),
        (5.159, 2.99, None),
        (-26.757, 0.4, (1.7859, 43.9)),
        (13.206, 0.408, None),  # 10
        (10.127, 1.34, (1.94595, 18)),
        (46.546, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.69, 2.114, (1.51835, 70.3)),
        (-14.238, 1.13, None),  # 15
        (6.946, 0.919, (1.94595, 18)),
        (3.99, d17, None),
        (11.88, 1.577, (1.51835, 70.3)),
        (-613.122, d19, None),
        (INF, 0.78, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-17")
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
