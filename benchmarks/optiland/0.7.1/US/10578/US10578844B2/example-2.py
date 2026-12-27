"""US10578844B2/example-2: zoom lens, 25 elements, 71.4 to 196 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d12, d15, d45
    1: (71.4, 4.1, 17.1, 1.0, 31.75, 11.22, 37.348579),
    2: (140.0, 4.1, None, 28.185, 14.785, 1.0, 37.3521),
    3: (196.0, 4.1, None, 36.224, 1.0, 6.746, 37.357483),
}


def rows(d5, d12, d15, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (87.518, 1.2, (1.84666, 23.8)),  # 1
        (65.375, 11.303, (1.433848, 95.23)),
        (-521.284, 0.1, None),
        (69.096, 7.026, (1.49782, 82.57)),
        (259.776, d5, None),  # 5
        (92.515, 1.2, (1.883, 40.66)),
        (29.776, 5.926, None),
        (-92.5, 1.2, (1.5168, 63.88)),
        (31.244, 5.682, (1.84666, 23.8)),
        (-1012.688, 14.564, None),  # 10
        (-44.515, 1.2, (1.95, 29.37)),
        (-127.638, d12, None),
        (99.131, 1.2, (1.95, 29.37)),
        (41.603, 5.065, (1.6779, 50.67)),
        (-88.036, d15, None),  # 15
        (184.53, 2.883, (1.49782, 82.57)),
        (-127.449, 0.1, None),
        (INF, 0.1, None),  # 18: stop
        (68.409, 2.965, (1.49782, 82.57)),
        (2003.175, 0.1, None),  # 20
        (39.865, 3.276, (1.49782, 82.57)),
        (126.969, 2.609, None),
        (-93.904, 1.2, (1.651, 56.24)),
        (16.856, 3.445, (1.85026, 32.35)),
        (25.191, 17.785, None),  # 25
        (35.428, 1.2, (1.84666, 23.8)),
        (21.655, 5.108, (1.49782, 82.57)),
        (-171.432, 0.1, None),
        (33.206, 3.538, (1.49782, 82.57)),
        (-872.482, 0.1, None),  # 30
        (39.698, 3.189, (1.49782, 82.57)),
        (-218.559, 1.0, None),
        (34.641, 1.2, (1.883, 40.66)),
        (17.547, 4.063, None),
        (108.037, 1.2, (1.883, 40.66)),  # 35
        (17.905, 2.721, (1.84666, 23.8)),
        (31.029, 5.953, None),
        (-20.014, 1.2, (1.83481, 42.73)),
        (-33.721, 0.1, None),
        (155.95, 5.037, (1.80518, 25.45)),  # 40
        (-26.603, 5.976, None),
        (-21.724, 1.2, (1.883, 40.66)),
        (-91.209, 0.1, None),
        (42.254, 4.806, (1.49782, 82.57)),
        (-300.388, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10578844B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
