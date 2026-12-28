"""US8767313B2/embodiment-1: zoom lens, 24 elements, 10 to 350 mm, f/2 to 3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d14, d22, d25
    1: (10.0, 2.0, 28.81, 0.96, 117.04, 4.0),
    2: (60.0, 2.0, 5.24, 81.47, 26.27, 14.26),
    3: (350.0, 3.67, 0.9, 108.39, 12.68, 0.92),
}


def rows(d14, d22, d25):
    """Surfaces 1 to 46: radius, thickness, (index, Abbe number)."""
    return [
        (-366.344, 4.0, (1.7725, 49.6)),  # 1
        (282.863, 1.0, None),
        (229.846, 7.85, (1.78472, 25.7)),
        (502.001, 2.0, None),
        (536.065, 10.65, (1.59522, 67.7)),  # 5
        (-338.895, 0.12, None),
        (328.568, 2.68, (1.84666, 23.8)),
        (151.888, 4.35, None),
        (247.993, 13.97, (1.43387, 95.1)),
        (-324.876, 13.75, None),  # 10
        (122.522, 15.53, (1.43387, 95.1)),
        (-7767.241, 0.12, None),
        (106.612, 9.9, (1.5924, 68.3)),
        (235.302, d14, None),
        (115.096, 1.0, (1.816, 46.6)),  # 15
        (18.223, 6.82, None),
        (-89.049, 6.48, (1.80518, 25.4)),
        (-17.561, 1.0, (1.816, 46.6)),
        (103.729, 0.25, None),
        (30.815, 6.97, (1.56732, 42.8)),  # 20
        (-63.862, 1.0, (1.883, 40.8)),
        (184.822, d22, None),
        (-44.988, 1.0, (1.79952, 42.2)),
        (57.57, 3.41, (1.92286, 21.3)),
        (914.365, d25, None),  # 25
        (INF, 1.3, None),  # 26: stop
        (1384.436, 5.25, (1.62041, 60.3)),
        (-51.145, 0.2, None),
        (110.527, 4.21, (1.51823, 58.9)),
        (-161.931, 0.2, None),  # 30
        (43.436, 9.1, (1.48749, 70.2)),
        (-61.248, 1.5, (1.834, 37.2)),
        (91.884, 42.5, None),
        (-9205.397, 4.94, (1.51823, 58.9)),
        (-54.256, 0.7, None),  # 35
        (68.482, 1.5, (1.79952, 42.2)),
        (29.516, 6.45, (1.51823, 59)),
        (188.141, 0.33, None),
        (33.043, 7.87, (1.48749, 70.2)),
        (-67.049, 1.5, (1.7859, 44.2)),  # 40
        (122.181, 3.87, None),
        (-148.214, 2.04, (1.51823, 58.9)),
        (-125.9, 5.5, None),
        (INF, 37.5, (1.60342, 38)),
        (INF, 20.25, (1.51633, 64.2)),  # 45
        (INF, 8.55, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8767313B2/embodiment-1")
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
