"""US10353171B2/example-3: zoom lens, 23 elements, 24.72 to 290.86 mm, f/4.12 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d28, d31, d37, d40
    1: (24.72, 4.12, 41.19, 0.69, 29.33, 2.42, 1.0, 11.28, 1.0, 14.37),
    2: (90.83, 5.0, 13.4, 36.77, 9.51, 1.0, 8.71, 11.05, 5.48, 32.56),
    3: (290.86, 5.88, 4.25, 67.77, 0.59, 2.4, 7.67, 20.62, 20.13, 30.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.01361e-07, 2.50588e-08, -3.4814e-11, 4.64746e-14),
    9: (0.0, -1.97615e-05, -3.80863e-08, 0.0, 0.0),
    17: (0.0, -5.89468e-06, -3.70002e-09, -2.36358e-12, -2.05744e-14),
    18: (0.0, 6.90751e-06, -3.915e-09, 0.0, 0.0),
    28: (0.0, 5.47126e-06, -8.28986e-09, -1.65522e-11, -1.78623e-13),
    37: (0.0, -7.62243e-06, -7.72939e-09, 2.74005e-12, -3.54345e-14),
}  # fmt: skip


def rows(d7, d15, d23, d28, d31, d37, d40):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (238.414, 2.1, (1.95375, 32.3)),  # 1
        (106.904, 6.14, (1.497, 81.5)),
        (-2696.186, 0.15, None),
        (100.111, 5.67, (1.497, 81.5)),
        (1039.311, 0.15, None),  # 5
        (78.303, 5.25, (1.497, 81.5)),
        (247.955, d7, None),
        (382.72, 1.0, (1.85135, 40.1)),
        (15.693, 9.93, None),
        (-20.916, 0.8, (1.497, 81.5)),  # 10
        (76.879, 0.15, None),
        (58.907, 4.49, (1.92119, 24)),
        (-39.904, 3.5, None),
        (-21.252, 0.85, (1.95375, 32.3)),
        (-33.913, d15, None),  # 15
        (INF, 0.39, None),  # 16: stop
        (25.08, 7.85, (1.6398, 34.5)),
        (-83.068, 0.15, None),
        (52.557, 5.62, (1.51633, 64.1)),
        (-151.305, 0.15, None),  # 20
        (-349.132, 0.9, (2.001, 29.1)),
        (18.277, 6.54, (1.51742, 52.4)),
        (190.216, d23, None),
        (31.222, 0.8, (2.00069, 25.5)),
        (16.268, 9.12, (1.762, 40.1)),  # 25
        (702.918, 0.73, None),
        (1024.579, 2.77, (1.58313, 59.4)),
        (-45.978, d28, None),
        (184.776, 3.56, (2.00069, 25.5)),
        (-26.133, 0.75, (1.95375, 32.3)),  # 30
        (41.415, d31, None),
        (86.68, 1.1, (2.001, 29.1)),
        (18.513, 7.29, (1.61293, 37)),
        (1330.468, 0.15, None),
        (121.215, 11.4, (1.71736, 29.5)),  # 35
        (-17.028, 1.3, (1.91082, 35.3)),
        (17502.678, d37, None),
        (63.16, 3.42, (1.85478, 24.8)),
        (349.39, 1.3, (2.001, 29.1)),
        (131.704, d40, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10353171B2/example-3")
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
