"""US11221463B2/example-10: zoom lens, 13 elements, 8.12 to 24.5 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19, d23
    1: (8.12, 4.08, 57.335, 25.55, 25.31, 1.0, 15.78),
    2: (14.11, 4.08, None, 9.0, 14.52, 14.84, 16.98),
    3: (24.5, 4.08, None, 2.0, 4.93, 36.77, 20.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.92584e-05, -8.39791e-08, 5.75328e-11, -4.27366e-13),
    4: (-0.781, 1.70583e-05, 5.38913e-08, -1.73871e-09, 2.42852e-12),
    8: (0.0, -7.7525e-06, 9.15822e-08, 0.0, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0),
    11: (0.0, -4.31833e-06, 4.1758e-08, -4.15153e-10, 0.0),
    12: (0.0, 1.64697e-05, -3.69696e-08, -9.62939e-10, 0.0),
    20: (0.0, 1.48594e-06, 3.10005e-08, 0.0, 0.0),
    21: (0.0, 1.01577e-05, 1.29864e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (95.655, 2.4, (1.7725, 49.6)),  # 1
        (18.253, 1.55, None),
        (20.505, 2.5, (1.7432, 49.34)),
        (10.549, 12.8, None),
        (-33.462, 1.8, (1.437, 95.1)),  # 5
        (35.22, 4.91, (1.90043, 37.37)),
        (-327.767, d7, None),
        (39.857, 2.1, (1.55332, 71.68)),
        (177.985, d9, None),
        (INF, 1.3, None),  # 10: stop
        (15.005, 6.27, (1.497, 81.54)),
        (-92.931, 2.41, None),
        (35.061, 2.08, (1.437, 95.1)),
        (260.524, 1.0, (1.816, 46.62)),
        (21.619, 0.6, None),  # 15
        (30.355, 4.53, (1.497, 81.61)),
        (-9.731, 0.9, (1.816, 46.62)),
        (17.803, 3.74, (1.54072, 47.23)),
        (-15.828, d19, None),
        (31.573, 4.8, (1.4971, 81.56)),  # 20
        (-59.56, 1.0, None),
        (-67.926, 1.5, (2.001, 29.13)),
        (-261.754, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11221463B2/example-10")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
