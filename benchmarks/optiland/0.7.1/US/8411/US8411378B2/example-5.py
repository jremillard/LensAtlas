"""US8411378B2/example-5: zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (6.06, 1.85, 39.345, 30.79, 4.96, 3.92),
    2: (8.49, 2.03, None, 18.2, 6.91, 4.79),
    3: (11.9, 2.32, None, 9.73, 10.69, 5.57),
    4: (16.69, 2.69, None, 3.26, 16.07, 7.17),
    5: (23.5, 3.64, None, 2.01, 28.97, 3.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.898, 4.94412e-05, 5.12783e-08, -3.52831e-09, -2.6388e-12),
    8: (-0.869, 1.24216e-05, 1.18371e-06, 0.0, 0.0),
    9: (0.0, 4.55665e-05, 1.32355e-06, 0.0, 0.0),
    15: (0.0, 2.41865e-05, -8.36542e-07, 0.0, 0.0),
    18: (0.0, -1.81199e-04, 2.47633e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (24.308, 1.3, (1.58313, 59.38)),  # 1
        (12.456, 4.68, None),
        (-73.175, 1.2, (1.816, 46.62)),
        (12.817, 2.87, None),
        (19.872, 2.63, (2.00069, 25.46)),  # 5
        (70.108, d6, None),
        (INF, 0.34, None),  # 7: stop
        (15.669, 1.99, (1.7432, 49.34)),
        (336.46, 0.1, None),
        (8.306, 2.54, (1.734, 51.47)),  # 10
        (16.309, 0.8, (1.76182, 26.52)),
        (6.314, 2.02, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (19.39, 2.5, (1.51633, 64.14)),
        (-14.108, d15, None),  # 15
        (18.851, 2.7, (1.48749, 70.23)),
        (-36.406, d17, None),
        (-38.875, 1.0, (1.58313, 59.38)),
        (INF, 1.0, None),
        (INF, 0.5, (1.54771, 62.84)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8411378B2/example-5")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
