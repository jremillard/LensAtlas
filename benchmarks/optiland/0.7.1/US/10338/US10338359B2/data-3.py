"""US10338359B2/data-3: zoom lens, 14 elements, 4.07 to 159.31 mm, f/1.65 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d17, d23, d25
    1: (4.07, 1.65, 38.5, 0.52, 30.3, 5.39, 2.86, 4.36, 1.97),
    2: (39.62, 3.0, 4.55, 24.77, 6.06, 2.84, 0.89, 7.67, 3.18),
    3: (159.31, 4.9, 1.15, 30.09, 0.73, 0.49, 0.81, 1.89, 11.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.831665, 2.3125e-05, 4.40949e-07, 4.80355e-09),
    17: (0.0, 1.20953e-04, 1.80874e-07, 0.0),
    22: (-0.37381, -1.01992e-04, -4.01433e-07, -4.16124e-08),
    23: (0.0, 2.29459e-04, -8.56894e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d17, d23, d25):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (52.639, 1.4, (2.00069, 25.5)),  # 1
        (35.816, 5.41, (1.497, 81.5)),
        (201.153, 0.15, None),
        (41.082, 2.91, (1.59522, 67.7)),
        (123.708, 0.1, None),  # 5
        (30.7, 3.09, (1.59522, 67.7)),
        (71.843, d7, None),
        (41.302, 0.65, (2.001, 29.1)),
        (6.713, 4.82, None),
        (-30.942, 2.01, (1.95906, 17.5)),  # 10
        (-11.476, 0.45, (1.91082, 35.3)),
        (25.266, 0.16, None),
        (15.297, 1.52, (1.95906, 17.5)),
        (61.954, d14, None),
        (INF, d15, None),  # 15: stop
        (12.972, 3.46, (1.6935, 53.2)),
        (-29.43, d17, None),
        (1359.11, 0.5, (2.00069, 25.5)),
        (12.092, 0.1, None),
        (8.803, 1.46, (1.497, 81.5)),  # 20
        (12.758, 2.05, None),
        (10.101, 2.71, (1.55332, 71.7)),
        (-14.182, d23, None),
        (-108.793, 0.4, (1.95375, 32.3)),
        (7.392, d25, None),  # 25
        (20.768, 1.99, (1.80518, 25.4)),
        (-16.752, 2.28, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10338359B2/data-3")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
