"""US10254519B2/example-7: zoom lens, 19 elements, 115.1 to 172.35 mm, f/3.89 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d25, d29, d32, d34
    1: (115.1, 3.89, 10.76, 36.928, 2.861, 22.554, 38.792693),
    2: (172.35, 5.82, None, 2.0, 12.52, 3.086, 83.523249),
}


def rows(d25, d29, d32, d34):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.0, (1.84666, 23.78)),  # 1
        (65.7156, 2.408, None),
        (133.1096, 6.347, (1.603, 65.44)),
        (-123.5925, 0.2, None),
        (132.9251, 4.23, (1.618, 63.34)),  # 5
        (-4863.7382, 0.2, None),
        (49.2419, 8.193, (1.59319, 67.9)),
        (-1419.3583, 1.358, None),
        (-360.7282, 1.0, (1.804, 46.6)),
        (67.2891, 0.984, None),  # 10
        (98.3174, 5.536, (1.84666, 23.78)),
        (-80.3928, 1.0, (1.67003, 47.14)),
        (57.3075, 30.568, None),
        (-1099.7948, 2.91, (1.7432, 49.26)),
        (-117.83, 0.491, None),  # 15
        (-335.2753, 1.0, (1.7495, 35.25)),
        (29.7653, 8.235, (1.734, 51.51)),
        (-59.6194, 1.0, None),
        (-410.0361, 1.0, (1.804, 46.6)),
        (25.6785, 4.226, (1.80518, 25.45)),  # 20
        (67.4218, 3.042, None),
        (INF, 3.998, None),  # 22: stop
        (-34.6979, 1.0, (1.54072, 46.97)),
        (-106.2485, 2.595, (1.834, 37.18)),
        (-62.3688, d25, None),  # 25
        (102.3629, 5.273, (1.603, 65.44)),
        (-190.8223, 0.765, None),
        (97.0702, 4.965, (1.5168, 63.88)),
        (-516.8391, d29, None),
        (90.012, 6.672, (1.603, 65.44)),  # 30
        (-89.3631, 1.0, (1.84666, 23.78)),
        (476.1681, d32, None),
        (960.7503, 1.0, (1.744, 44.81)),
        (45.9732, d34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10254519B2/example-7")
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
