"""US11921268B2/example-7: zoom lens, 25 elements, 20.7 to 49 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d17, d25, d28, d29, d34, d45
    1: (20.7, 2.22, 46.27, 1.0, 1.0, 19.37, 4.82, 7.5, 30.68, 39.0),
    2: (30.67, 2.22, 35.2, 6.0, 22.31, 5.44, 8.93, 2.04, 18.14, 40.5),
    3: (49.0, 2.22, 23.82, 11.0, 43.62, 2.94, 1.62, 1.17, 1.01, 42.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.07773e-06, -1.09011e-09, 5.81164e-13, -1.96448e-16, 2.87217e-20),
    9: (0.0, -1.52208e-06, 3.6676e-10, -1.39217e-13, 3.64352e-17, 0.0),
    17: (0.0, 2.22472e-07, 3.95687e-11, -1.83418e-14, 2.25726e-17, 0.0),
    30: (0.0, -1.20352e-06, 2.95319e-10, -1.11556e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d15, d17, d25, d28, d29, d34, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (226.584, 2.8, (1.83481, 42.7)),  # 1
        (36.972, 12.49, None),
        (86.714, 2.0, (1.8919, 37.1)),
        (49.097, 17.47, None),
        (-64.883, 1.7, (1.56384, 60.7)),  # 5
        (215.292, 2.8, None),
        (148.55, 8.19, (1.85478, 24.8)),
        (-207.952, 2.5, None),
        (89.351, 11.9, (1.53775, 74.7)),
        (-139.423, 4.64, None),  # 10
        (181.617, 2.0, (1.85478, 24.8)),
        (59.97, 15.26, (1.43875, 94.7)),
        (-136.573, 0.2, None),
        (501.211, 6.32, (1.6398, 34.5)),
        (-425.241, d15, None),  # 15
        (1433.812, 9.39, (1.43875, 94.7)),
        (-65.281, d17, None),
        (146.883, 1.2, (1.6968, 55.5)),
        (33.685, 7.22, None),
        (-79.281, 1.0, (1.43875, 94.7)),  # 20
        (65.218, 0.2, None),
        (48.618, 4.78, (1.7888, 28.4)),
        (-13420.611, 4.11, None),
        (-50.361, 1.1, (1.9165, 31.6)),
        (-87.759, d25, None),  # 25
        (-104.734, 1.1, (1.6968, 55.5)),
        (132.388, 1.95, (2.00069, 25.5)),
        (197.912, d28, None),
        (INF, d29, None),  # 29: stop
        (73.202, 6.93, (1.83481, 42.7)),  # 30
        (-78.43, 0.2, None),
        (-521.807, 6.47, (1.68893, 31.1)),
        (-41.212, 1.1, (2.001, 29.1)),
        (-677.782, d34, None),
        (38.882, 8.55, (1.497, 81.5)),  # 35
        (3136.536, 0.2, None),
        (53.839, 1.1, (2.001, 29.1)),
        (24.976, 11.09, (1.53775, 74.7)),
        (-469.207, 0.1, None),
        (46.797, 8.63, (1.92286, 18.9)),  # 40
        (-55.054, 1.1, (1.85478, 24.8)),
        (29.928, 7.04, None),
        (110.579, 8.11, (1.43875, 94.7)),
        (-25.875, 1.1, (2.00069, 25.5)),
        (-56.066, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11921268B2/example-7")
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
