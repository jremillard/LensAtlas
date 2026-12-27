"""US9182575B2/embodiment-5: zoom lens, 7 elements, 4.267 to 20.475 mm, f/2.99 to 6.29. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.2668, 2.99449, 41.0556, 11.8326, 1.7085, 3.9935, 1.02162),
    2: (10.4194, 5.07586, None, 2.5052, 7.7422, 5.4718, 1.02626),
    3: (20.4753, 6.29349, None, 0.15, 23.0251, 1.8315, 1.016562),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 2.17331e-04, -5.7476e-06, 5.32242e-08, 7.72352e-10, 2.59391e-11, 3.03642e-13, -1.87017e-14),
    2: (-1.47346, 1.50049e-03, 1.66066e-06, 1.22327e-07, -1.49908e-09, -1.13887e-10, 6.9781e-12, 1.72221e-12),
    5: (-0.390818, -1.15574e-04, -1.47326e-07, -5.3048e-07, 6.29464e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (43.599, 0.3, (1.883, 40.8)),  # 1
        (4.572, 1.87, None),
        (7.15, 1.6, (1.92287, 18.9)),
        (11.328, d4, None),
        (4.236, 2.0, (1.7725, 49.6)),  # 5
        (9.394, 0.5, (1.64769, 33.8)),
        (3.671, 0.48, None),
        (8.251, 0.5, (1.76183, 26.5)),
        (4.053, 2.0, (1.60311, 60.6)),
        (-11.607, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (48.099, 1.6, (1.60311, 60.6)),
        (-28.053, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9182575B2/embodiment-5")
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
