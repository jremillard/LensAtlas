"""US7885013B2/example-1: zoom lens, 9 elements, 5.09 to 49.2 mm, f/3.22 to 6. Optiland 0.7.1.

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
    1: (5.09, 3.22, 40.61, 0.18, 16.03, 2.81, 3.98),
    2: (8.84, 4.16, 23.615, 3.42, 12.14, 8.01, 3.33),
    3: (15.85, 4.92, 13.43, 8.37, 8.57, 11.62, 3.64),
    4: (28.34, 5.67, 7.695, 12.73, 5.7, 15.18, 3.32),
    5: (49.2, 6.0, 4.48, 16.17, 1.75, 16.59, 3.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.81891e-06, 2.74618e-09, -2.00369e-10, 1.08689e-12),
    4: (9.661, -1.41838e-05, -5.59393e-07, 1.82188e-08, -1.50719e-10),
    5: (0.42, 3.41139e-05, 5.5248e-06, -3.10379e-07, 2.5304e-09),
    8: (-1.493, -3.62339e-04, -2.3427e-06, 1.00616e-07, -6.28966e-09),
    10: (1.006, -1.09878e-03, -2.81148e-05, -2.28722e-06, 5.34921e-10),
    11: (-5.208, 3.43986e-04, 9.45047e-06, -2.32836e-06, 2.56249e-07),
    15: (0.0, 5.71049e-05, -2.81592e-06, 0.0, 0.0),
    16: (0.0, 1.3103e-04, -5.22363e-06, 4.69431e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.448, 0.8, (2.0017, 20.64)),  # 1
        (17.142, 3.62, (1.7725, 49.6)),
        (-205.108, d3, None),
        (-255.591, 0.8, (1.83481, 42.71)),
        (6.84, 2.6, None),  # 5
        (-173.737, 1.63, (2.10225, 16.79)),
        (-18.519, 0.8, (1.83481, 42.71)),
        (49.763, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.805, 2.49, (1.6935, 53.21)),  # 10
        (-19.622, 0.13, None),
        (5.459, 1.46, (1.497, 81.54)),
        (37.187, 0.78, (2.0033, 28.27)),
        (3.624, d14, None),
        (31.175, 2.98, (1.7433, 49.33)),  # 15
        (-14.538, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-1")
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
