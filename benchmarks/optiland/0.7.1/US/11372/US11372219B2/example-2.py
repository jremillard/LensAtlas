"""US11372219B2/example-2: zoom lens, 17 elements, 8 to 16 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d13, d19, d28
    1: (8.0, 4.12, 69.7, 24.41, 1.52, 2.31, 3.49),
    2: (14.67, 4.12, 55.87, 4.57, 1.34, 2.48, 16.74),
    3: (16.0, 4.12, 53.52, 2.62, 1.27, 2.55, 19.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.53571e-06, -5.06204e-09, 4.88628e-12, -1.853e-15, 2.73266e-20, 2.02336e-22),
    2: (-0.670065, 5.33306e-07, -7.83132e-09, 3.85625e-13, -7.53499e-15, 8.79029e-18, -3.67394e-21),
    5: (0.0, -1.36163e-05, 8.77109e-09, -1.12972e-10, 2.77577e-13, -2.79925e-16, 7.55759e-20),
    28: (0.0, 4.97175e-05, 9.95061e-08, 6.20192e-10, -2.21474e-11, 1.43368e-13, -3.74149e-16),
}  # fmt: skip


def rows(d12, d13, d19, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (54.891, 2.9, (1.7725, 49.6)),  # 1
        (21.099, 11.54, None),
        (47.796, 2.3, (1.43875, 94.7)),
        (25.806, 5.18, None),
        (27.639, 2.1, (2.00069, 25.5)),  # 5
        (19.073, 7.22, None),
        (78.241, 1.3, (2.0509, 26.9)),
        (21.05, 6.98, None),
        (-42.212, 1.15, (1.59522, 67.7)),
        (97.173, 0.15, None),  # 10
        (40.667, 6.91, (1.85478, 24.8)),
        (-56.23, d12, None),
        (INF, d13, None),  # 13: stop
        (28.464, 0.65, (1.95906, 17.5)),
        (11.436, 4.8, (1.85025, 30.1)),  # 15
        (-350.486, 0.62, None),
        (-37.382, 0.65, (1.883, 40.8)),
        (14.136, 4.39, (1.92286, 20.9)),
        (-134.377, d19, None),
        (13.687, 0.95, (2.0509, 26.9)),  # 20
        (10.662, 6.39, (1.497, 81.5)),
        (-51.948, 0.15, None),
        (16.159, 0.95, (2.0509, 26.9)),
        (9.292, 9.56, (1.497, 81.5)),
        (-36.546, 0.92, None),  # 25
        (-19.039, 1.2, (1.90043, 37.4)),
        (20.738, 7.01, (1.497, 81.5)),
        (-30.499, d28, None),
        (-85.83, 5.19, (1.804, 46.6)),
        (-34.699, 10.0, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11372219B2/example-2")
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
