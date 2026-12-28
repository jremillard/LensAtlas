"""US12669687B2/example-5: zoom lens, 15 elements, 28.8 to 67.9 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d23, d25, d28
    1: (28.8, 2.88, 34.93, 0.85, 23.29, 1.76, 14.14, 13.0),
    2: (50.0, 2.88, None, 16.48, 7.35, 2.21, 13.73, 23.33),
    3: (67.9, 2.88, None, 27.47, 2.9, 1.0, 15.15, 30.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -9.51958e-06, 3.27515e-08, -6.64755e-10, 3.31255e-12, -7.78473e-15),
    14: (0.0, -6.21422e-06, 2.98009e-08, -6.6284e-10, 3.56637e-12, -8.29869e-15),
    20: (0.0, -4.06926e-06, -4.50722e-08, 1.02428e-10, -1.37819e-12, 1.60037e-15),
    21: (0.0, 1.13553e-05, -3.1866e-08, 4.63977e-11, -1.17301e-12, 1.72462e-15),
}  # fmt: skip


def rows(d2, d9, d23, d25, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (70.085, 7.3, (1.497, 81.7)),  # 1
        (-1574.782, d2, None),
        (60.612, 1.6, (1.8919, 37.1)),
        (21.042, 9.52, None),
        (-77.202, 1.25, (1.60311, 60.6)),  # 5
        (23.779, 5.97, (1.90366, 31.3)),
        (-399.826, 3.48, None),
        (-33.442, 1.0, (1.8515, 40.8)),
        (-68.541, d9, None),
        (INF, 0.6, None),  # 10: stop
        (40.797, 3.56, (2.001, 29.1)),
        (3588.308, 3.82, None),
        (88.425, 3.79, (1.58313, 59.4)),
        (-75.107, 2.3, None),
        (-42.118, 1.2, (1.77047, 29.7)),  # 15
        (122.233, 2.24, None),
        (INF, 1.2, (1.85478, 24.8)),
        (25.603, 6.52, (1.497, 81.7)),
        (-54.236, 1.0, None),
        (50.362, 4.17, (1.58313, 59.4)),  # 20
        (-173.006, 0.2, None),
        (73.842, 7.91, (1.59522, 67.7)),
        (-30.992, d23, None),
        (73.148, 1.1, (1.6134, 44.3)),
        (23.688, d25, None),  # 25
        (-46.222, 1.3, (1.744, 44.8)),
        (38.043, 5.96, (1.92286, 20.9)),
        (-264.067, d28, None),
        (INF, 2.0, (1.544, 66.3)),
        (INF, 1.09, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12669687B2/example-5")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
