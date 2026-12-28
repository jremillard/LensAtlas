"""US7885013B2/example-15: zoom lens, 9 elements, 5.11 to 49.05 mm, f/3.29 to 6. Optiland 0.7.1.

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
    1: (5.11, 3.29, None, 0.25, 15.5, 3.44, 4.0),
    2: (8.7, 4.22, 23.895, 3.62, 11.83, 8.35, 3.46),
    3: (15.87, 4.99, 13.42, 8.56, 8.2, 12.33, 3.75),
    4: (28.19, 5.61, 7.705, 13.2, 5.41, 15.15, 3.43),
    5: (49.05, 6.0, 4.5, 16.42, 1.4, 16.86, 3.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.94392e-06, 5.89517e-09, -2.47525e-10, 1.30153e-12),
    4: (0.0, 9.88808e-06, -2.28574e-06, 7.63451e-08, -6.47994e-10),
    5: (0.0, 2.28618e-04, 1.24535e-05, -5.66191e-07, 4.2711e-08),
    6: (0.0, 3.04014e-04, -7.11e-07, 8.93657e-07, -1.62614e-08),
    8: (0.0, -9.92982e-05, -2.54438e-06, 4.71636e-07, -1.9972e-08),
    10: (0.0, -6.50584e-04, -1.72392e-05, -1.40723e-06, 4.91904e-08),
    11: (0.0, 3.1858e-04, -1.69612e-05, -1.30044e-06, 1.11576e-07),
    15: (0.0, 6.38253e-05, -1.25797e-06, 0.0, 0.0),
    16: (0.0, 8.12873e-05, -2.41254e-06, 2.35806e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (26.649, 0.8, (1.94595, 17.98)),  # 1
        (19.024, 3.57, (1.76802, 49.24)),
        (-131.627, d3, None),
        (-76.902, 0.8, (1.85135, 40.1)),
        (6.873, 2.45, None),  # 5
        (-49.076, 0.7, (1.76802, 49.24)),
        (18.933, 1.76, (2.10225, 16.79)),
        (226.488, d8, None),
        (INF, 0.3, None),  # 9: stop
        (5.456, 2.38, (1.6935, 53.21)),  # 10
        (-19.21, 0.1, None),
        (5.302, 1.46, (1.497, 81.54)),
        (27.733, 0.51, (2.0033, 28.27)),
        (3.419, d14, None),
        (25.975, 2.63, (1.76802, 49.24)),  # 15
        (-16.829, d16, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7885013B2/example-15")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
