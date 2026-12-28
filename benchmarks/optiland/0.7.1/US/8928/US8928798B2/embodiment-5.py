"""US8928798B2/embodiment-5: zoom lens, 27 elements, 8.9 to 801 mm, f/1.9 to 4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d17, d26, d28
    1: (8.9, 1.9, 31.72, 2.0, 275.59, 8.46, 3.72),
    2: (350.2, 1.9, 0.9, 180.19, 46.48, 51.22, 11.88),
    3: (801.0, 4.1, 0.39, 187.83, 8.18, 67.81, 25.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0000000919498, 6.70476e-07, -1.43152e-10, -2.22365e-13, 5.51501e-16, -3.86383e-19),
    21: (0.0, 2.34245e-07, -1.604e-10, 5.93069e-14, -7.64404e-18, 1.22988e-21),
    26: (0.0, 9.1226e-07, 2.61217e-10, -3.41702e-14, 3.66918e-17, -1.30386e-20),
}  # fmt: skip


def rows(d10, d17, d26, d28):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (3977.133, 6.0, (1.834, 37.2)),  # 1
        (346.254, 2.0, None),
        (346.53, 23.0, (1.43387, 95.1)),
        (-893.949, 24.05, None),
        (382.4, 24.0, (1.43387, 95.1)),  # 5
        (-694.807, 0.1, None),
        (244.452, 17.0, (1.43387, 95.1)),
        (794.833, 1.03, None),
        (175.228, 15.5, (1.497, 81.5)),
        (326.122, d10, None),  # 10
        (-26376.987, 2.2, (2.00069, 25.5)),
        (41.982, 10.0, None),
        (-43.092, 1.45, (1.883, 40.8)),
        (-194.801, 1.21, None),
        (-4335.171, 7.33, (1.95906, 17.5)),  # 15
        (-43.834, 2.5, (1.7725, 49.6)),
        (4376.688, d17, None),
        (84.472, 12.87, (1.43875, 94.9)),
        (-330.088, 0.1, None),
        (90.194, 11.23, (1.43875, 94.9)),  # 20
        (-1114.043, 0.1, None),
        (118.465, 2.0, (1.84666, 23.8)),
        (68.366, 12.65, (1.43875, 94.9)),
        (-404.695, 1.0, None),
        (277.223, 5.29, (1.497, 81.5)),  # 25
        (-467.172, d26, None),
        (-257.714, 2.0, (1.43875, 94.9)),
        (66.535, d28, None),
        (INF, 5.0, None),  # 29: stop
        (-101.536, 1.5, (1.883, 40.8)),  # 30
        (102.155, 0.25, None),
        (37.053, 3.66, (1.84666, 23.8)),
        (295.062, 6.67, None),
        (-57.652, 1.6, (1.85026, 32.3)),
        (125.994, 1.5, None),  # 35
        (-109.652, 3.83, (1.84666, 23.8)),
        (-27.08, 1.6, (1.7859, 44.2)),
        (-305.858, 1.0, None),
        (INF, 15.22, (1.67003, 47.2)),
        (177.401, 3.5, None),  # 40
        (-1985.195, 4.23, (1.48749, 70.2)),
        (-41.691, 0.7, None),
        (910.578, 1.55, (1.8, 29.8)),
        (40.827, 5.76, (1.48749, 70.2)),
        (-61.926, 0.2, None),  # 45
        (69.105, 4.68, (1.48749, 70.2)),
        (-64.619, 1.62, (1.883, 40.8)),
        (-214.779, 0.2, None),
        (61.187, 4.06, (1.48749, 70.2)),
        (-116.896, 5.0, None),  # 50
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928798B2/embodiment-5")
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
