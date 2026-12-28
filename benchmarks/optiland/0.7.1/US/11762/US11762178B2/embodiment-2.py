"""US11762178B2/embodiment-2: zoom lens, 7 elements, 28.02 to 12.25 mm, f/3.81 to 2.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d11
    1: (28.02, 3.81, 5.55, 0.03, 5.77, 5.76),
    2: (16.37, 3.34, 9.55, 6.88, 3.7, 0.98),
    3: (12.25, 2.77, 12.85, 10.75, 0.54, 0.27),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -2.39e-03, 6.8623e-05, -1.3503e-06, 6.436e-09, -2.75e-10, 5.5339e-12, -3.1488e-13),
    8: (0.0, -1.92e-03, 9.1762e-05, -3.0886e-07, -9.8462e-09, 5.5977e-10, -9.2928e-12, 5.1821e-13),
}  # fmt: skip


def rows(d4, d8, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (-57.9533, 10.0, (1.52, 64.2)),  # 1
        (-154.246, 0.6, None),
        (-14.1402, 1.0, (1.63, 62.4)),
        (71.9797, d4, None),
        (7.3617, 4.22, (1.76, 50.1)),  # 5: stop
        (-49.717, 0.5405, None),
        (16.4368, 0.8408, (1.67, 20.4)),
        (5.988, d8, None),
        (15.167, 1.8982, (1.69, 42)),
        (-7.6371, 0.6, (1.57, 69.1)),  # 10
        (6320.196, d11, None),
        (-19.9598, 1.3, (1.92, 21.5)),
        (-1433.7, 11.9393, None),
        (INF, 0.21, (1.52, 64.2)),
        (INF, 0.29, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11762178B2/embodiment-2")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
