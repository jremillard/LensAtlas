"""US10663703B2/data-4: zoom lens, 21 elements, 28.84 to 77.8 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d36
    1: (28.84, 2.06, 36.87, 3.47, 16.63, 7.83, 15.28),
    2: (44.96, 2.06, 25.7, 18.39, 8.99, 3.44, 23.29),
    3: (77.8, 2.06, 15.54, 35.68, 1.85, 1.0, 33.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 4.39158e-06, -9.82898e-10, 2.69004e-12, -1.15093e-15, 6.67612e-18),
    20: (0.0, 2.9907e-06, -2.29872e-09, -1.18958e-12, 3.78487e-15, -2.25763e-18),
    31: (0.0, -1.47587e-05, -1.30088e-08, 2.79729e-11, -7.52442e-14, 1.40883e-16),
}  # fmt: skip


def rows(d5, d15, d23, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (185.69, 2.1, (1.89286, 20.4)),  # 1
        (102.616, 5.96, (1.59522, 67.7)),
        (506.983, 0.15, None),
        (60.547, 6.61, (1.76385, 48.5)),
        (145.49, d5, None),  # 5
        (196.972, 1.4, (1.883, 40.8)),
        (23.897, 8.29, None),
        (-66.605, 1.1, (1.59282, 68.6)),
        (27.915, 4.65, (1.90366, 31.3)),
        (94.203, 0.5, None),  # 10
        (115.549, 8.99, (1.72825, 28.5)),
        (-23.106, 1.1, (1.883, 40.8)),
        (-77.496, 3.91, None),
        (-25.285, 1.2, (1.95375, 32.3)),
        (-39.935, d15, None),  # 15
        (INF, 0.3, None),  # 16: stop
        (57.217, 5.76, (1.804, 46.6)),
        (-14821.675, 0.15, None),
        (48.154, 8.94, (1.7725, 49.5)),
        (-101.713, 5.94, None),  # 20
        (-56.728, 1.4, (1.85025, 30.1)),
        (29.702, 7.73, (1.497, 81.5)),
        (318.842, d23, None),
        (46.088, 5.77, (1.497, 81.5)),
        (-2453.348, 0.15, None),  # 25
        (44.616, 6.25, (1.59522, 67.7)),
        (-342.571, 0.25, None),
        (40.473, 1.4, (2.001, 29.1)),
        (33.629, 9.25, (1.497, 81.5)),
        (-70.003, 0.15, None),  # 30
        (180.669, 1.4, (1.854, 40.4)),
        (24.228, 3.96, (1.48749, 70.2)),
        (38.371, 6.68, None),
        (-35.992, 1.4, (1.59522, 67.7)),
        (42.748, 6.75, (2.00069, 25.5)),  # 35
        (-218.385, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10663703B2/data-4")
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
