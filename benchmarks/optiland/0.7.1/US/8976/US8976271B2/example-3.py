"""US8976271B2/example-3: zoom lens, 16 elements, 4.62 to 90.27 mm, f/1.66 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d29
    1: (4.62, 1.66, 33.0, 0.75, 37.82, 9.89, 3.63),
    2: (9.71, 1.88, 17.16, 15.65, 22.92, 7.94, 5.57),
    3: (42.94, 2.69, 4.0, 33.04, 5.53, 6.42, 7.09),
    4: (90.27, 3.5, 1.9, 38.03, 0.54, 12.03, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (-1.27123, -1.25967e-06, 3.75341e-09, -3.08875e-09, 5.88552e-11, 4.97575e-14),
}  # fmt: skip


def rows(d7, d14, d24, d29):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (295.7, 2.75, (1.8061, 33.3)),  # 1
        (54.695, 12.36, (1.43875, 94.9)),
        (-164.648, 0.28, None),
        (64.541, 7.9, (1.43387, 95.1)),
        (-1787.494, 0.2, None),  # 5
        (41.571, 6.53, (1.72916, 54.7)),
        (121.74, d7, None),
        (29.045, 1.05, (1.883, 40.8)),
        (7.595, 5.1, None),
        (-31.677, 0.95, (1.83481, 42.7)),  # 10
        (23.837, 0.2, None),
        (15.622, 2.56, (1.92286, 18.9)),
        (162.193, 0.85, (1.59282, 68.6)),
        (56.85, d14, None),
        (INF, 0.72, None),  # 15: stop
        (INF, 6.44, None),
        (613.295, 0.8, (1.83481, 42.7)),
        (17.223, 2.69, (1.80518, 25.4)),
        (-104.938, 0.2, None),
        (-251.445, 4.03, (1.58313, 59.4)),  # 20
        (-10.187, 0.85, (1.762, 40.1)),
        (33.709, 0.2, None),
        (29.883, 3.3, (1.62299, 58.2)),
        (-21.973, d24, None),
        (96.299, 1.86, (1.6968, 55.5)),  # 25
        (-50.732, 0.2, None),
        (33.997, 0.85, (1.84666, 23.9)),
        (13.453, 4.33, (1.6968, 55.5)),
        (-109.01, d29, None),
        (INF, 0.8, (1.5242, 60)),  # 30
        (INF, 2.43, (1.544, 70)),
        (INF, 1.5, None),
        (INF, 20.0, (1.58913, 61.1)),
        (INF, 0.5, (1.5, 60)),
        (INF, 0.8, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8976271B2/example-3")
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
