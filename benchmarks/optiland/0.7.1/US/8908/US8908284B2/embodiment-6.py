"""US8908284B2/embodiment-6: zoom lens, 13 elements, 18.5 to 50.1 mm, f/3.6 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13, d19, d25, d29
    1: (18.5, 3.6, 36.44, 0.6, 12.77, 4.75, 1.37, 2.5, 11.63, 0.493504),
    2: (34.43, 4.77, 21.64, 8.76, 4.43, 5.72, 0.4, 2.5, 22.68, 0.504704),
    3: (50.1, 5.88, 15.25, 12.91, 0.6, 6.3, 0.15, 2.17, 33.72, 0.501816),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.0000424489, -1.19387e-05, 1.29199e-08, -3.04608e-10, -7.90463e-12, 0.0),
    18: (-3.61129, -1.06487e-04, -6.11011e-06, -8.02222e-08, -1.71559e-09, 6.43346e-11),
    19: (-3.06807, 1.39684e-04, -5.13683e-06, -1.03318e-07, 2.01327e-09, -1.17453e-12),
    23: (2.66621, -2.46434e-05, -7.14075e-08, 1.40114e-09, -4.63147e-12, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d19, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (56.19, 1.7, (1.92286, 18.9)),  # 1
        (40.237, 4.75, (1.7725, 49.6)),
        (573.674, d3, None),
        (45.473, 1.2, (1.85135, 40.1)),
        (10.869, 7.3, None),  # 5
        (-24.954, 1.0, (1.7725, 49.6)),
        (-226.662, 0.15, None),
        (32.276, 2.2, (1.92286, 18.9)),
        (305.369, d9, None),
        (20.159, 1.9, (1.7725, 49.6)),  # 10
        (-1578.072, d11, None),
        (-21.285, 0.55, (1.83481, 42.7)),
        (39.963, d13, None),
        (13.443, 3.5, (1.72916, 54.7)),
        (-14.797, 0.8, (1.80809, 22.8)),  # 15
        (-27.609, 0.8, None),
        (INF, 2.0, None),  # 17: stop
        (21.4, 1.85, (1.58313, 59.4)),
        (40.298, d19, None),
        (-154.216, 0.6, (1.90366, 31.3)),  # 20
        (25.487, 6.67, None),
        (26.255, 2.0, (1.52996, 55.8)),
        (33.979, 1.2, None),
        (137.466, 1.4, (1.80518, 25.4)),
        (-190.013, d25, None),  # 25
        (INF, 1.21, (1.51633, 64.1)),
        (INF, 1.1, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8908284B2/embodiment-6")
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
