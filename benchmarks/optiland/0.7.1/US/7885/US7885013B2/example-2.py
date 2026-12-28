"""US7885013B2/example-2: zoom lens, 9 elements, 5.09 to 49.13 mm, f/3.22 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.09, 3.22, 40.58, 0.18, 15.93, 2.63, 4.02),
    2: (8.86, 4.13, 23.565, 3.38, 11.89, 7.72, 3.52),
    3: (15.82, 4.89, 13.455, 8.35, 8.46, 11.35, 3.76),
    4: (28.26, 5.54, 7.705, 12.85, 5.56, 14.54, 3.52),
    5: (49.13, 6.0, 4.495, 16.11, 1.74, 16.42, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.60141e-06, -6.14494e-10, -1.66413e-10, 9.968e-13),
    4: (9.661, -6.41121e-05, -3.7513e-07, 3.89598e-08, -3.76958e-10),
    5: (0.42, -2.06875e-05, 4.78893e-06, -5.64122e-07, 1.10339e-08),
    8: (-1.493, -3.76904e-04, 7.91618e-07, 1.71181e-08, -5.12772e-09),
    10: (0.971, -1.16819e-03, -2.45336e-05, -3.08002e-06, 2.76241e-08),
    11: (-4.177, 6.64728e-04, 3.58772e-05, -4.27344e-06, 6.89037e-07),
    15: (0.0, 4.94926e-05, -3.22056e-06, 0.0, 0.0),
    16: (0.0, 1.33322e-04, -5.96091e-06, 5.14652e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.75, 0.8, (2.10225, 16.79)),  # 1
        (19.118, 3.62, (1.76802, 49.24)),
        (-178.118, d3, None),
        (-285.349, 0.8, (1.83481, 42.71)),
        (6.941, 2.47, None),  # 5
        (-267.977, 1.78, (2.10225, 16.79)),
        (-18.223, 0.8, (1.83481, 42.71)),
        (40.283, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.411, 2.57, (1.6935, 53.21)),  # 10
        (-22.837, 0.02, None),
        (5.448, 1.46, (1.497, 81.54)),
        (34.274, 0.62, (2.0033, 28.27)),
        (3.582, d14, None),
        (36.56, 3.31, (1.76802, 49.24)),  # 15
        (-14.197, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-2")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
