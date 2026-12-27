"""US9182575B2/embodiment-1: zoom lens, 8 elements, 4.552 to 21.582 mm, f/2.89 to 6.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (4.5524, 2.89303, 41.9012, 13.1497, 3.3156, 3.4987, 0.815254),
    2: (10.2934, 4.73146, None, 4.0849, 10.566, 3.1751, 0.791104),
    3: (21.582, 6.08515, None, 0.3, 23.8497, 2.6397, 0.743906),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.07504e-04, 1.79274e-05, -3.76493e-07, -1.8722e-09, 1.70356e-10, -1.74409e-12, 0.0),
    2: (-3.88161, 3.04951e-03, -1.5745e-04, 1.09635e-05, -4.51143e-07, 8.77171e-09, -2.02447e-11, -1.21955e-12),
    5: (0.0, -5.29795e-04, -1.86252e-05, -1.72108e-06, 2.29543e-07, 4.49667e-10, -1.70054e-09, 0.0),
    14: (0.0, 6.43797e-04, -1.59684e-04, 1.78702e-05, -1.01388e-06, 2.02058e-08, 0.0, 0.0),
    15: (0.0, 1.00911e-03, -1.8149e-04, 1.93687e-05, -1.05735e-06, 2.05281e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (376.903, 0.1, (1.772, 50)),  # 1
        (5.006, 2.02, None),
        (8.818, 1.171, (1.99537, 20.7)),
        (14.8, d4, None),
        (4.764, 1.223, (1.80434, 40.8)),  # 5
        (20.425, 0.15, None),
        (6.321, 0.976, (1.72, 50.3)),
        (83.092, 0.01, (1.56732, 42.8)),
        (83.092, 0.3, (1.84666, 23.8)),
        (3.46, 0.798, None),  # 10
        (25.798, 0.558, (1.834, 37.3)),
        (-25.424, 0.448, None),
        (INF, d13, None),  # 13: stop
        (30.817, 1.383, (1.51835, 70.3)),
        (-14.498, d15, None),  # 15
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9182575B2/embodiment-1")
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
