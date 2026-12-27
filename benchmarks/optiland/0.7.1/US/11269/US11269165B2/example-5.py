"""US11269165B2/example-5: zoom lens, 12 elements, 15.45 to 67.9 mm, f/3.93 to 7.31. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d2, d8, d14, d17, d19, d21, d23
    1: (15.45, 3.93, 42.4, 0.44, 14.34, 3.19, 2.5, 4.98, 0.8, 12.4),
    2: (37.46, 5.64, None, 13.26, 4.04, 1.31, 1.86, 7.5, 5.11, 22.39),
    3: (67.9, 7.31, None, 23.04, 0.8, 1.14, 1.39, 8.14, 21.73, 24.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    17: (0.0, 1.15592e-04, -1.12329e-06, 7.29338e-08, -3.97268e-09, 5.47289e-11),
    20: (0.0, 5.14039e-05, -2.27979e-06, 6.14878e-08, -1.24789e-09, 1.03195e-11),
    21: (0.0, 1.46631e-05, -1.60734e-06, 3.2865e-08, -5.34487e-10, 3.62883e-12),
}  # fmt: skip


def rows(d2, d8, d14, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.906, 4.05, (1.59282, 68.6)),  # 1
        (178.294, d2, None),
        (68.64, 0.8, (2.0509, 26.9)),
        (11.645, 5.22, None),
        (-30.797, 0.7, (1.497, 81.5)),  # 5
        (19.833, 0.79, None),
        (19.686, 2.89, (1.92286, 20.9)),
        (143.641, d8, None),
        (23.677, 1.61, (2.0509, 26.9)),
        (-230.793, 1.89, None),  # 10
        (19.523, 2.47, (1.618, 63.3)),
        (-19.345, 0.5, (2.00069, 25.5)),
        (25.424, 2.23, None),
        (INF, d14, None),  # 14: stop
        (15.087, 0.5, (1.83481, 42.7)),  # 15
        (7.584, 4.64, (1.61881, 63.9)),
        (-16.097, d17, None),
        (-110.079, 0.5, (1.6134, 44.3)),
        (14.834, d19, None),
        (-54.976, 1.5, (1.5311, 55.9)),  # 20
        (-2568.724, d21, None),
        (45.139, 2.32, (1.963, 24.1)),
        (176.222, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11269165B2/example-5")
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
