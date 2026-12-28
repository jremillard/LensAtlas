"""US8446679B2/table-1: zoom lens, 8 elements, 18.6 to 53 mm, f/3.6 to 6.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d16, d18
    1: (18.6, 3.6, 43.0, 16.072, 5.471, 3.003, 3.000644),
    2: (28.01, 4.9, 28.2, 10.253, 3.178, 13.049, 3.002204),
    3: (53.0, 6.7, 15.1, 2.0, 1.354, 34.774, 3.005408),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -3.003e-05, 5.68e-07, 6.042e-09),
    10: (0.0, 1.112e-04, 3.802e-07, 8.883e-09),
    11: (0.0, 5.288e-05, -4.674e-08, 0.0),
    13: (0.0, 1.021e-04, 2.72e-06, -6.838e-09),
    14: (0.0, 5.377e-05, 1.964e-06, 6.335e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-1334.671, 1.2, (1.618, 63.4)),  # 1
        (12.871, 3.3, None),
        (16.395, 2.2, (1.84666, 23.8)),
        (25.167, d4, None),
        (INF, 1.0, None),  # 5: stop
        (14.14, 4.215, (1.497, 81.6)),
        (-15.047, 1.1, (1.90366, 31.3)),
        (-75.813, 2.834, None),
        (29.029, 3.823, (1.59201, 67)),
        (-17.34, d10, None),  # 10
        (-104.029, 1.5, (1.52538, 56.3)),
        (25.683, 1.215, None),
        (-54.738, 2.36, (1.63548, 23.9)),
        (-28.914, 4.225, None),
        (-8.87, 1.2, (1.58913, 61.2)),  # 15
        (-19.156, d16, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446679B2/table-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
