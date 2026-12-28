"""US12393002B2/example-5: zoom lens, 17 elements, 11.33 to 23.3 mm, f/4.08 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d10, d26, d28, d30, d32
    1: (11.33, 4.08, 62.35, 31.31, 1.4, 9.65, 1.34, 14.83),
    2: (17.14, 4.08, None, 14.87, 2.08, 8.97, 12.44, 12.87),
    3: (23.3, 4.12, None, 6.22, 2.59, 8.46, 23.09, 11.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 6.47302e-05, -2.29202e-07, 5.86104e-10, -1.05964e-12, 1.37744e-15, -8.86881e-19),
    4: (-0.750843, 7.46936e-05, -1.827e-07, -2.68916e-10, 2.54737e-12, -5.55262e-15, 3.33412e-18),
    25: (0.0, -2.23064e-05, -6.28235e-08, 7.24431e-11, -1.42742e-12, -7.58488e-16, 0.0),
    30: (0.0, 3.94581e-05, 6.47504e-08, -2.02428e-10, 4.2981e-14, 3.69126e-15, 0.0),
}  # fmt: skip


def rows(d10, d26, d28, d30, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (48.538, 2.1, (1.76385, 48.5)),  # 1
        (21.514, 6.8, None),
        (41.518, 2.6, (1.58313, 59.4)),
        (19.615, 11.68, None),
        (-272.695, 1.3, (1.497, 81.5)),  # 5
        (37.773, 3.45, None),
        (-13097.059, 1.2, (1.43875, 94.7)),
        (26.973, 3.42, None),
        (32.744, 4.4, (1.72047, 34.7)),
        (377.895, d10, None),  # 10
        (INF, 0.5, None),
        (22.168, 0.9, (1.883, 40.8)),
        (13.223, 6.36, (1.51633, 64.1)),
        (-23.367, 1.6, None),
        (-20.976, 0.7, (1.83481, 42.7)),  # 15
        (23.672, 2.79, (2.00069, 25.5)),
        (-426.85, 1.0, None),
        (INF, 1.95, None),  # 18: stop
        (28.067, 0.8, (2.0509, 26.9)),
        (18.874, 4.3, (1.497, 81.5)),  # 20
        (-68.734, 0.8, (1.755, 52.3)),
        (41.203, 0.15, None),
        (23.795, 5.71, (1.43875, 94.7)),
        (-30.878, 0.15, None),
        (26.669, 6.09, (1.497, 81.5)),  # 25
        (-31.98, d26, None),
        (43.537, 0.75, (1.72916, 54.7)),
        (23.468, d28, None),
        (-22.555, 1.5, (1.854, 40.4)),
        (-92.996, d30, None),  # 30
        (167.684, 5.58, (1.497, 81.5)),
        (-64.072, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12393002B2/example-5")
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
