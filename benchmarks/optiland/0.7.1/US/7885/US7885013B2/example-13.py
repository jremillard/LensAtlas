"""US7885013B2/example-13: zoom lens, 9 elements, 5.1 to 49.21 mm, f/3.27 to 6. Optiland 0.7.1.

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
    1: (5.1, 3.27, 40.63, 0.18, 16.03, 3.02, 3.98),
    2: (8.78, 4.19, 23.79, 3.45, 12.17, 8.04, 3.42),
    3: (15.75, 4.94, 13.56, 8.37, 8.49, 11.65, 3.8),
    4: (28.21, 5.67, 7.76, 12.76, 5.69, 15.2, 3.38),
    5: (49.21, 6.0, 4.495, 16.18, 1.76, 16.64, 3.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.30333e-06, 2.48277e-09, -1.15085e-10, 5.00853e-13),
    4: (9.661, -6.45703e-05, -3.41266e-07, 2.96809e-08, -2.94996e-10),
    5: (0.42, 2.39561e-05, 4.75914e-06, -4.61329e-07, 1.26489e-08),
    8: (-1.493, -3.85138e-04, -1.26117e-06, 6.50838e-09, -5.27597e-09),
    10: (1.007, -7.28139e-04, -8.13409e-06, -1.80592e-06, 1.36333e-07),
    11: (-10.317, 9.53729e-04, 4.31457e-05, -1.37217e-06, 6.57763e-07),
    15: (0.0, 4.17738e-05, -1.04874e-06, 0.0, 0.0),
    16: (0.0, 1.13058e-04, -2.39178e-06, 2.38835e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.09, 0.8, (2.0017, 20.64)),  # 1
        (16.881, 3.62, (1.7725, 49.6)),
        (-237.72, d3, None),
        (19139.546, 0.8, (1.83481, 42.71)),
        (7.022, 2.48, None),  # 5
        (-246.009, 1.43, (2.10225, 16.79)),
        (-18.939, 0.8, (1.83481, 42.71)),
        (36.202, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.737, 2.49, (1.6935, 53.21)),  # 10
        (-75.021, 0.37, None),
        (7.276, 1.46, (1.6516, 58.55)),
        (6.906, 0.79, (2.10225, 16.79)),
        (3.848, d14, None),
        (33.027, 2.99, (1.7433, 49.33)),  # 15
        (-13.749, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-13")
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
