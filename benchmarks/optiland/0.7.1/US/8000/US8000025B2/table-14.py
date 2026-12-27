"""US8000025B2/table-14: zoom lens, 11 elements, 4.299 to 47.396 mm, f/3.28 to 5.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.2986, 3.28208, 42.0251, 0.305, 15.5017, 3.8901, 3.6538, 0.874071),
    2: (13.8551, 4.2453, None, 8.8771, 5.0021, 3.686, 8.5042, 0.86173),
    3: (47.3961, 5.13352, None, 18.0441, 1.24, 12.7948, 2.9441, 0.874292),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -8.24968e-04, -1.09073e-06, 2.17711e-05, -5.02279e-06, 2.35314e-07, 1.63202e-07, -1.54658e-08),
    15: (0.0, 1.49679e-03, 1.3124e-04, 1.4607e-06, -1.18079e-06, -9.13721e-08, 2.62896e-07, -2.45633e-08),
    20: (0.0, -7.69541e-04, 7.69065e-05, -1.40933e-05, 9.19495e-07, -1.81967e-08, -1.78801e-09, 7.53515e-11),
    21: (0.0, -7.47072e-04, 4.18687e-05, -9.53545e-06, 6.77844e-07, -2.96255e-08, 8.034e-11, 2.04568e-11),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.834, 0.75, (1.84666, 23.8)),  # 1
        (19.106, 0.01, (1.56732, 42.8)),
        (19.106, 2.85, (1.497, 81.6)),
        (101.864, 0.15, None),
        (20.12, 2.179, (1.72916, 54.7)),  # 5
        (67.88, d6, None),
        (48.573, 0.4, (1.883, 40.8)),
        (5.258, 2.883, None),
        (-30.097, 0.4, (1.7859, 43.9)),
        (11.972, 0.464, None),  # 10
        (10.02, 1.389, (1.94595, 18)),
        (45.193, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.072, 1.854, (1.51835, 70.3)),
        (-14.78, 1.106, None),  # 15
        (10.461, 0.4, (1.80518, 25.5)),
        (3.453, 0.45, None),
        (4.629, 1.001, (1.60342, 38)),
        (7.268, d19, None),
        (12.443, 1.577, (1.51835, 70.3)),  # 20
        (-178.174, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8000025B2/table-14")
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
