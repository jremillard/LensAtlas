"""US8164674B2/example-8: zoom lens, 9 elements, 5.052 to 48.618 mm, f/3.46 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.05222, 3.45733, 40.355, 0.3, 15.54135, 3.12752, 2.99646, 0.38762),
    2: (15.64959, 5.46433, None, 8.95746, 7.00824, 11.76251, 2.58029, 0.40968),
    3: (48.61822, 6.0, None, 20.8311, 1.14616, 13.77409, 1.67884, 0.41724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.1816, 2.4275e-05, 1.5552e-07, -1.2323e-09, -5.5582e-14, -1.5183e-14),
    3: (0.0, 8.1025e-06, 5.073e-09, -2.1711e-13, -9.2625e-13, 0.0),
    4: (0.0, -9.5505e-05, 3.1085e-06, -5.6103e-08, -4.154e-12, 4.9459e-12),
    5: (0.0, -1.143e-05, 4.6127e-06, 3.1134e-07, 9.1662e-09, -9.5412e-10),
    8: (0.0, -2.9611e-04, -4.9393e-06, -2.1103e-07, 1.0337e-08, -8.2485e-11),
    10: (0.0, -4.1069e-04, -4.3482e-06, 1.2134e-05, -2.2848e-06, 1.8506e-07),
    11: (0.0, 8.8913e-04, 5.0547e-05, 3.0961e-06, -1.0022e-07, 5.9925e-08),
    15: (0.0, -3.7979e-04, 8.7055e-06, 0.0, 0.0, 0.0),
    16: (0.0, -4.0106e-04, 1.1291e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (25.6405, 4.2, (1.58913, 61.14)),  # 1
        (-31.4271, 0.1, (1.63419, 23.39)),
        (-121.4819, d3, None),
        (466.277, 0.8, (1.85135, 40.1)),
        (6.2001, 3.194, None),  # 5
        (-144.1358, 1.7176, (1.94595, 17.98)),
        (-13.9448, 0.7, (1.7432, 49.34)),
        (135.0549, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.8621, 2.6443, (1.59201, 67.02)),  # 10
        (-21.2524, 0.101, None),
        (7.3526, 1.7622, (1.497, 81.54)),
        (-6.1516, 0.4187, (1.62004, 36.26)),
        (3.4116, d14, None),
        (35.3139, 4.0519, (1.52542, 55.78)),  # 15
        (-9.9116, d16, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8164674B2/example-8")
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
