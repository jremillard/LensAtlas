"""US12399352B2/example-2: zoom lens, 13 elements, 18.5 to 54.02 mm, f/4.12 to 6.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d12, d19, d21, d23, d25
    1: (18.5, 4.12, 48.65, 0.69, 29.53, 3.66, 2.96, 4.64, 6.84, 23.41),
    2: (31.67, 5.26, None, 9.3, 12.55, 4.49, 2.2, 5.41, 26.62, 19.49),
    3: (54.02, 6.48, None, 24.76, 0.36, 5.66, 0.84, 6.76, 39.18, 29.34),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, 5.20682e-05, 5.88541e-07, 4.66887e-09, -5.97942e-11),
    23: (0.0, 4.72873e-05, 3.63857e-07, 4.3045e-09, -3.23834e-11),
}  # fmt: skip


def rows(d2, d10, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (57.137, 5.05, (1.62041, 60.3)),  # 1
        (181.038, d2, None),
        (92.646, 1.5, (1.8707, 40.7)),
        (18.435, 5.04, None),
        (53.487, 1.3, (1.7725, 49.6)),  # 5
        (20.012, 7.39, None),
        (-38.576, 1.2, (1.497, 81.6)),
        (66.841, 0.25, None),
        (38.597, 5.51, (1.91082, 35.3)),
        (-90.457, d10, None),  # 10
        (135.23, 2.47, (1.59282, 68.6)),
        (-104.831, d12, None),
        (INF, 1.17, None),  # 13: stop
        (22.495, 1.0, (1.755, 52.3)),
        (14.326, 4.05, (1.55032, 75.5)),  # 15
        (-136.741, 0.97, None),
        (37.075, 3.53, (1.59282, 68.6)),
        (-17.869, 1.0, (1.883, 40.8)),
        (-62.442, d19, None),
        (40.861, 1.2, (1.8707, 40.7)),  # 20
        (16.342, d21, None),
        (-22.506, 2.5, (1.5311, 55.9)),
        (-17.759, d23, None),
        (-74.828, 4.73, (1.497, 81.6)),
        (-36.656, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12399352B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
