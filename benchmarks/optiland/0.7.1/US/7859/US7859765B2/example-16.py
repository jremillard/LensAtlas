"""US7859765B2/example-16: zoom lens, 9 elements, 6.46 to 18.61 mm, f/3.42 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.46, 3.42, 33.515, 0.4, 14.32, 5.38, 7.9),
    2: (10.9, 4.4, None, 3.39, 6.28, 8.15, 10.18),
    3: (18.61, 6.0, None, 0.5, 1.8, 20.21, 5.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.2723e-04, -9.75416e-06, -1.0144e-06, 0.0),
    6: (22.009, -1.79552e-05, 5.75292e-06, -1.82073e-06, 7.77447e-08),
    9: (0.0, -1.30102e-05, 2.52036e-06, -2.3812e-07, 1.01733e-08),
    11: (0.0, -2.76435e-05, 4.56133e-06, 2.14489e-09, 0.0),
    14: (0.0, 1.25753e-03, 2.46703e-05, 5e-06, 0.0),
    15: (0.0, -1.36063e-04, 4.1636e-05, -4.11322e-06, 1.57461e-07),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.883, 40.76)),  # 1
        (8.928, 1.23, None),
        (986.24, 6.5, (1.883, 40.76)),
        (-501.23, 0.2, None),
        (45.459, 1.5, (1.8061, 40.92)),  # 5
        (-21.131, d6, None),
        (-15.577, 0.8, (1.883, 40.76)),
        (11.157, 1.54, (1.82114, 24.06)),
        (-139.139, d9, None),
        (INF, -0.5, None),  # 10: stop
        (5.644, 2.3, (1.58313, 59.38)),
        (7.012, 0.6, (1.84666, 23.78)),
        (4.46, 2.5, (1.59201, 67.02)),
        (344.818, d14, None),
        (-6.264, 1.0, (1.497, 81.54)),  # 15
        (-6.615, d16, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.27, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-16")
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
