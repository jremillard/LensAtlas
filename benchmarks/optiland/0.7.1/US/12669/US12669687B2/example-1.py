"""US12669687B2/example-1: zoom lens, 15 elements, 28.8 to 67.9 mm, f/2.88 to 2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d16, d19, d23, d25, d28
    1: (28.8, 2.88, 34.93, 0.85, 21.64, 4.86, 2.0, 3.22, 12.68, 13.0),
    2: (49.0, 2.88, None, 15.7, 7.73, 2.83, 4.04, 3.12, 12.78, 23.93),
    3: (67.9, 2.92, None, 26.56, 2.9, 2.01, 4.86, 2.0, 13.9, 32.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (0.0, -5.91734e-06, -1.25922e-08, -6.96192e-11, -1.24634e-13, 3.32938e-16),
    14: (0.0, -2.81431e-06, -1.15888e-08, -1.2081e-10, 3.67743e-13, -6.62375e-16),
    20: (0.0, -2.16306e-06, -3.51669e-08, 3.80997e-12, -8.02806e-13, 7.68937e-16),
    21: (0.0, 1.35282e-05, -2.86368e-08, 3.89958e-11, -1.08816e-12, 1.8361e-15),
}  # fmt: skip


def rows(d2, d9, d16, d19, d23, d25, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (71.698, 7.4, (1.497, 81.7)),  # 1
        (-1074.771, d2, None),
        (95.769, 1.6, (1.8919, 37.1)),
        (22.455, 7.05, None),
        (-369.959, 1.25, (1.60311, 60.6)),  # 5
        (22.126, 7.0, (1.90366, 31.3)),
        (412.508, 4.86, None),
        (-36.457, 1.0, (1.8515, 40.8)),
        (-89.252, d9, None),
        (INF, 0.65, None),  # 10: stop
        (43.928, 3.45, (2.001, 29.1)),
        (-750.0, 2.4, None),
        (106.432, 3.7, (1.58313, 59.4)),
        (-70.798, 2.33, None),
        (-41.445, 1.2, (1.77047, 29.7)),  # 15
        (220.269, d16, None),
        (INF, 1.2, (1.85478, 24.8)),
        (28.842, 6.1, (1.497, 81.7)),
        (-56.203, d19, None),
        (55.622, 3.8, (1.58313, 59.4)),  # 20
        (-248.88, 0.2, None),
        (69.909, 7.75, (1.59522, 67.7)),
        (-31.69, d23, None),
        (71.379, 1.1, (1.6134, 44.3)),
        (23.38, d25, None),  # 25
        (-53.964, 1.3, (1.744, 44.8)),
        (43.097, 4.8, (1.92286, 20.9)),
        (-750.0, d28, None),
        (INF, 2.0, (1.544, 66.3)),
        (INF, 1.09, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12669687B2/example-1")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
