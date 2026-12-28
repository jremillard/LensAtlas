"""US11175485B2/example-7: zoom lens, 17 elements, 72.1 to 292 mm, f/4.61 to 5.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d26, d30
    1: (72.1, 4.61, 16.76, 2.0, 43.342, 2.0, 19.235, 38.522777),
    2: (99.9, 4.79, 11.95, 25.429, 33.718, 3.21, 18.025, 41.373574),
    3: (292.0, 5.87, 4.14, 72.273, 2.0, 3.71, 17.525, 61.524976),
}


def rows(d5, d13, d22, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (268.8673, 3.827, (1.48749, 70.31)),  # 1
        (-1922.6559, 0.2, None),
        (111.586, 1.7, (1.62004, 36.4)),
        (61.6123, 8.761, (1.497, 81.73)),
        (-1745.4439, d5, None),  # 5
        (124.2629, 1.0, (1.7725, 49.62)),
        (34.3759, 7.147, None),
        (35.3149, 5.189, (1.60342, 38.03)),
        (-190.5775, 1.0, (1.7725, 49.62)),
        (75.4448, 4.904, None),  # 10
        (-65.296, 1.0, (1.67003, 47.14)),
        (37.2634, 3.301, (1.80518, 25.45)),
        (119.9726, d13, None),
        (80.9765, 3.968, (1.7725, 49.62)),
        (-78.4621, 0.2, None),  # 15
        (33.212, 5.701, (1.497, 81.73)),
        (-56.7466, 1.2, (1.85026, 32.35)),
        (108.8392, 1.685, None),
        (INF, 18.569, None),  # 19: stop
        (40.1917, 1.2, (1.85026, 32.35)),  # 20
        (18.3878, 4.752, (1.54814, 45.79)),
        (-98.0255, d22, None),
        (-121.4042, 2.367, (1.7552, 27.57)),
        (-36.6433, 2.111, None),
        (-37.5895, 1.0, (1.7725, 49.62)),  # 25
        (35.8631, d26, None),
        (-21.0, 1.3, (1.60311, 60.69)),
        (-30.2149, 0.2, None),
        (95.7916, 3.938, (1.67003, 47.14)),
        (-115.9256, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11175485B2/example-7")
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
