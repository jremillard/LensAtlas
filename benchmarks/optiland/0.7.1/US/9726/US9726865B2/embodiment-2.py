"""US9726865B2/embodiment-2: zoom lens, 16 elements, 28.82 to 102.34 mm, f/3.6 to 5.7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (28.82, 3.6, 38.0, 3.157, 19.652, 1.5, 11.402, 43.229786),
    2: (54.96, 4.6, 21.1, 17.72, 7.807, 7.612, 5.289, 58.618923),
    3: (102.34, 5.7, 11.6, 37.355, 1.7, 11.179, 1.723, 78.100198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.748e-06, 3.368e-09, -2.702e-11, 2.669e-13),
    24: (0.0, -6.024e-06, -2.658e-08, 6.928e-10, -3.893e-13),
    25: (0.0, 9.253e-06, -1.513e-09, 2.079e-10, 1.394e-12),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (317.915, 1.5, (1.84666, 23.8)),  # 1
        (114.678, 4.82, (1.72916, 54.7)),
        (-779.948, 0.1, None),
        (44.79, 4.44, (1.788, 47.4)),
        (60.024, d5, None),  # 5
        (61.391, 0.4, (1.52972, 42.7)),
        (61.391, 1.1, (1.883, 40.8)),
        (15.081, 6.13, None),
        (-51.515, 0.82, (1.72916, 54.7)),
        (48.231, 0.49, None),  # 10
        (29.5, 4.41, (1.76182, 26.5)),
        (-32.699, 0.61, None),
        (-23.744, 0.8, (1.883, 40.8)),
        (-102.204, d14, None),
        (INF, 3.66, None),  # 15: stop
        (53.039, 3.31, (1.618, 63.4)),
        (-52.837, 0.1, None),
        (25.42, 1.0, (1.80518, 25.4)),
        (14.919, 5.78, (1.497, 81.6)),
        (-115.174, d20, None),  # 20
        (-52.243, 2.25, (1.762, 40.1)),
        (19.185, 2.92, (1.84666, 23.8)),
        (124.09, d23, None),
        (154.222, 5.85, (1.618, 63.4)),
        (-27.944, 0.1, None),  # 25
        (-100.959, 1.0, (1.60342, 38)),
        (16.991, 7.5, (1.51633, 64.1)),
        (194.847, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9726865B2/embodiment-2")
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
