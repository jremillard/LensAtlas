"""US8760771B2/example-4: zoom lens, 17 elements, 18.6 to 103.95 mm, f/3.6 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17, d31
    1: (18.6, 3.6, 36.29, 0.9, 31.63, 3.12, 5.45, 35.642119),
    2: (50.0, 5.09, 15.28, 24.0, 7.05, 4.63, 3.94, 56.344158),
    3: (103.95, 5.88, 7.49, 48.93, 1.5, 7.52, 1.05, 67.19968),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    31: (0.0, 2.99992e-05, -4.29579e-08, 2.4214e-09, -2.39016e-11, -6.58966e-14),
}  # fmt: skip


def rows(d6, d13, d15, d17, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.5, None),  # 1
        (127.922, 2.0, (1.84666, 23.8)),
        (76.612, 6.62, (1.497, 81.5)),
        (1483.135, 0.15, None),
        (66.859, 5.86, (1.60738, 56.8)),  # 5
        (325.08, d6, None),
        (79.3, 1.45, (1.91082, 35.3)),
        (15.595, 8.1, None),
        (-84.291, 1.2, (1.83481, 42.7)),
        (42.66, 1.31, None),  # 10
        (30.665, 6.6, (1.84666, 23.8)),
        (-61.686, 1.1, (1.7725, 49.6)),
        (413.544, d13, None),
        (55.003, 1.64, (1.80518, 25.4)),
        (1371.106, d15, None),  # 15
        (-38.056, 0.7, (1.90366, 31.3)),
        (-408.051, d17, None),
        (23.61, 3.66, (1.60311, 60.6)),
        (-91.277, 1.17, None),
        (INF, 2.0, None),  # 20: stop
        (26.328, 5.54, (1.60311, 60.6)),
        (-23.088, 0.75, (1.8, 29.8)),
        (-67.471, 0.99, None),
        (-65.002, 0.7, (1.7495, 35.3)),
        (15.384, 1.91, (1.7725, 49.6)),  # 25
        (22.891, 1.68, None),
        (335.732, 3.52, (1.6668, 33)),
        (-9.868, 0.8, (1.72047, 34.7)),
        (630.852, 0.15, None),
        (27.288, 2.71, (1.854, 40.4)),  # 30
        (110.032, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8760771B2/example-4")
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
