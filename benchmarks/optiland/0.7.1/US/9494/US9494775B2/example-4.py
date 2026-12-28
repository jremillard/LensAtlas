"""US9494775B2/example-4: zoom lens, 13 elements, 12.89 to 62.65 mm, f/2.8 to 4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d25
    1: (12.89, 2.8, 35.42, 0.97, 30.34, 1.66, 2.07, 4.2),
    2: (22.96, 3.5, 24.49, 6.61, 15.36, 1.64, 2.89, 10.16),
    3: (62.65, 4.02, 10.18, 20.93, 0.36, 1.31, 9.85, 17.15),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.645059, -1.56968e-05, 2.42033e-08, 0.0),
    12: (0.0, 3.71787e-06, 7.01201e-08, 0.0),
    17: (0.0, -1.11386e-05, 3.79824e-07, 2.41366e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    24: (0.0, -1.22163e-05, 3.9574e-06, -2.73442e-08),
    25: (0.0, -3.2389e-05, 2.96566e-06, -2.20507e-08),
}  # fmt: skip


def rows(d3, d9, d16, d21, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.91, 1.1, (1.92286, 18.9)),  # 1
        (33.294, 5.27, (1.77886, 45.3)),
        (526.873, d3, None),
        (-1350.514, 0.75, (1.91082, 35.3)),
        (14.73, 7.04, None),  # 5
        (-31.538, 0.62, (1.713, 53.9)),
        (121.92, 0.06, None),
        (42.345, 2.53, (1.95906, 17.5)),
        (-193.584, d9, None),
        (INF, -0.1, None),  # 10
        (19.745, 3.32, (1.76802, 49.2)),
        (-314.415, 0.1, None),
        (11.193, 2.69, (1.48749, 70.2)),
        (25.293, 0.55, (2.00069, 25.5)),
        (13.11, 4.96, None),  # 15
        (INF, d16, None),  # 16: stop
        (21.189, 1.61, (1.6935, 53.2)),
        (67.777, 1.08, None),
        (-26.514, 0.65, (1.77299, 24.8)),
        (78.152, 4.5, (1.5019, 68.5)),  # 20
        (-18.19, d21, None),
        (-895.3, 2.5, (1.87471, 18.9)),
        (-52.314, 1.82, None),
        (-12.434, 0.7, (1.85135, 40.1)),
        (-20.046, d25, None),  # 25
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 6.82, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9494775B2/example-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
