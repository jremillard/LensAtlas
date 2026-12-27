"""US8885265B2/embodiment-4: zoom lens, 6 elements, 5.209 to 19.202 mm, f/3.17 to 6.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2093, 3.17326, 37.3248, 11.4897, 3.734, 2.9596, 0.423926),
    2: (10.0672, 4.44961, None, 4.3515, 8.4185, 2.7266, 0.400006),
    3: (19.2016, 6.76467, None, 0.5, 16.4571, 3.1365, 0.325031),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.89766e-04, 3.34058e-05, -1.39655e-05, 2.10384e-06, -1.78017e-07, 7.91973e-09, -1.39541e-10),
    4: (0.0, -7.3665e-04, -1.39273e-05, -1.44311e-06, 5.25714e-08, 8.19929e-10, 0.0, 0.0),
    9: (0.0, -3.91363e-03, 7.59386e-05, -1.61445e-04, 2.43895e-05, -2.65327e-07, 0.0, 0.0),
    11: (0.0, 1.92164e-04, -6.62355e-05, 9.2645e-06, -5.49878e-07, 1.06738e-08, 0.0, 0.0),
    12: (0.0, 6.70155e-04, -1.53888e-04, 1.74044e-05, -9.08975e-07, 1.66473e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (44.3037, 0.3, (1.72916, 54.7)),  # 1
        (5.0082, 1.6397, None),
        (7.8293, 1.2535, (1.6355, 23.9)),
        (14.2139, d4, None),
        (INF, -0.2, None),  # 5: stop
        (4.4625, 1.6149, (1.72916, 54.7)),
        (-6.7055, 0.5912, (1.62004, 36.3)),
        (23.4556, 0.4172, None),
        (7.4705, 0.9925, (1.6355, 23.9)),
        (3.7475, d10, None),  # 10
        (53.1485, 1.5476, (1.5431, 56)),
        (-13.5121, d12, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8885265B2/embodiment-4")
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
