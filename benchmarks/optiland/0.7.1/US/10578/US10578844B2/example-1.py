"""US10578844B2/example-1: zoom lens, 26 elements, 71.4 to 196 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d14, d17, d46
    1: (71.4, 4.1, 17.0, 1.0, 24.799, 23.916, 37.336711),
    2: (140.0, 4.1, 8.7, 37.026, 11.69, 1.0, 37.336229),
    3: (196.0, 4.1, 6.2, 47.716, 1.0, 1.0, 37.337447),
}


def rows(d5, d14, d17, d46):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (89.536, 1.2, (1.76182, 26.58)),  # 1
        (64.499, 9.366, (1.49782, 82.57)),
        (492.821, 0.1, None),
        (75.862, 6.55, (1.49782, 82.57)),
        (264.546, d5, None),  # 5
        (126.389, 4.319, (1.84666, 23.8)),
        (-94.375, 1.2, (1.61772, 49.81)),
        (25.634, 3.792, None),
        (231.776, 1.2, (1.90265, 35.72)),
        (46.195, 4.729, None),  # 10
        (39.709, 3.269, (1.80518, 25.45)),
        (159.426, 2.773, None),
        (-37.627, 1.2, (1.883, 40.66)),
        (-110.363, d14, None),
        (1669.225, 5.089, (1.816, 46.59)),  # 15
        (-27.674, 1.2, (1.95, 29.37)),
        (-57.219, d17, None),
        (INF, 0.1, None),  # 18: stop
        (128.237, 3.498, (1.883, 40.66)),
        (-84.529, 0.2, None),  # 20
        (38.419, 5.579, (1.5186, 69.89)),
        (-52.514, 1.2, (1.902, 25.26)),
        (574.136, 1.77, None),
        (-100.148, 1.2, (1.90265, 35.72)),
        (38.967, 2.586, None),  # 25
        (-70.46, 1.2, (1.7495, 35.25)),
        (23.945, 5.99, (1.80518, 25.45)),
        (-51.89, 21.537, None),
        (33.327, 3.074, (1.6935, 53.2)),
        (119.457, 0.1, None),  # 30
        (104.887, 1.2, (1.95, 29.37)),
        (24.444, 5.209, (1.5168, 63.88)),
        (-46.867, 0.1, None),
        (37.52, 2.904, (1.64, 60.19)),
        (224.916, 1.0, None),  # 35
        (30.011, 1.2, (1.883, 40.66)),
        (18.287, 4.085, None),
        (76.702, 3.755, (1.84666, 23.8)),
        (-23.239, 1.2, (1.883, 40.66)),
        (28.635, 5.759, None),  # 40
        (35.576, 2.746, (1.48749, 70.32)),
        (81.503, 3.814, None),
        (-27.066, 1.2, (1.883, 40.66)),
        (-67.449, 0.1, None),
        (51.239, 3.982, (1.71999, 50.27)),  # 45
        (-496.232, d46, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10578844B2/example-1")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
