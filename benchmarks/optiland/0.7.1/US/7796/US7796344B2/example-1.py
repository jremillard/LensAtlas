"""US7796344B2/example-1: zoom lens, 16 elements, 41.272 to 193.415 mm, f/3.59 to 6.26. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d9, d14, d24, d26, d30, d32
    1: (41.2718, 3.59391, 15.0327, 1.653, 8.5027, 16.9073, 15.3069, 2.7426, 19.8628, 0.990186),
    2: (89.3913, 4.6588, 6.8445, 22.71, 3.4756, 8.9078, 10.4853, 3.3486, 29.5727, 1.009283),
    3: (193.4154, 6.26304, 3.1916, 32.4306, 5.9904, 1.1313, 1.0412, 12.6422, 49.9904, 0.9951),
}


def rows(d5, d9, d14, d24, d26, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (79.8886, 1.2, (1.84666, 23.8)),  # 1
        (55.841, 4.3804, (1.497, 81.6)),
        (-538.0942, 0.2, None),
        (40.975, 4.1744, (1.48749, 70.4)),
        (171.3853, d5, None),  # 5
        (149.257, 0.8, (1.834, 37.3)),
        (19.2466, 4.9836, None),
        (31.3052, 2.4382, (1.84666, 23.8)),
        (795.709, d9, None),
        (-46.1198, 0.7994, (1.7725, 49.6)),  # 10
        (37.6576, 0.6844, None),
        (22.264, 1.3971, (1.92286, 20.9)),
        (26.5994, 8.9718, None),
        (INF, d14, None),  # 14: stop
        (-85.0334, 1.8033, (1.497, 81.6)),  # 15
        (-35.735, 0.1005, None),
        (165.7627, 2.0039, (1.497, 81.6)),
        (-69.0431, 0.2, None),
        (54.653, 0.8, (1.92286, 20.9)),
        (37.3204, 2.7914, (1.497, 81.6)),  # 20
        (-93.0267, 0.2, None),
        (33.5731, 3.545, (1.497, 81.6)),
        (-37.2171, 0.8022, (1.883, 40.8)),
        (-94.8361, d24, None),
        (3674.437, 0.7011, (1.7725, 49.6)),  # 25
        (23.1634, d26, None),
        (54.3214, 2.2774, (1.7552, 27.5)),
        (-46.5996, 0.1, None),
        (153.1881, 0.8, (1.83481, 42.7)),
        (25.4244, d30, None),  # 30
        (INF, 4.2, (1.5168, 64.2)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7796344B2/example-1")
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
