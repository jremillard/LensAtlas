"""US8149297B2/embodiment-6: zoom lens, 12 elements, 4.3 to 48.297 mm, f/3.3 to 5.09. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.3003, 3.30034, 42.2415, 0.3385, 15.7811, 3.8693, 3.7803, 0.882545),
    2: (13.8516, 4.30939, None, 9.0743, 4.9408, 3.7207, 8.4872, 0.876001),
    3: (48.2969, 5.0891, None, 19.1391, 1.0, 12.5542, 2.648, 0.876249),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (-0.12407, -1.65034e-03, -2.63288e-04, 1.09388e-04, -3.79097e-05, 5.75503e-06, -3.50589e-07, 2.34044e-09),
    20: (0.0, -8.55641e-04, 8.74534e-05, -9.57579e-06, 1.53163e-07, 1.18612e-08, -3.07707e-10, 0.0),
    21: (0.0, -9.31885e-04, 9.85909e-05, -1.39087e-05, 7.02514e-07, -2.23761e-08, 5.33044e-10, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (30.544, 0.75, (1.84666, 23.8)),  # 1
        (19.987, 0.01, (1.56732, 42.8)),
        (19.987, 2.87, (1.497, 81.6)),
        (120.239, 0.142, None),
        (20.774, 2.172, (1.72916, 54.7)),  # 5
        (67.871, d6, None),
        (41.357, 0.4, (1.883, 40.8)),
        (5.152, 2.915, None),
        (-27.955, 0.4, (1.7725, 49.6)),
        (11.372, 0.286, None),  # 10
        (9.425, 1.611, (1.92286, 20.9)),
        (65.841, d12, None),
        (INF, 0.3, None),  # 13: stop
        (4.35, 1.715, (1.497, 81.6)),
        (8241.759, 1.156, None),  # 15
        (7.934, 1.399, (1.80359, 40.8)),
        (31.146, 0.01, (1.56732, 42.8)),
        (31.146, 0.4, (1.84666, 23.8)),
        (5.058, d19, None),
        (11.63, 1.578, (1.51835, 70.3)),  # 20
        (-1903.051, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8149297B2/embodiment-6")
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
