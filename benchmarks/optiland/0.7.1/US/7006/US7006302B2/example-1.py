"""US7006302B2/example-1: zoom lens, 8 elements, 39.341 to 144.956 mm, f/6.06 to 13.36. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d13, d17
    1: (39.341, 6.06, 28.101, 3.0, 11.33, 7.81),
    2: (102.006, 10.2, 11.633, 13.62, 4.11, 32.24),
    3: (144.956, 13.36, 8.297, 15.87, 2.22, 48.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 2.67741e-04, 8.94559e-07, -1.35793e-08, -6.37372e-10),
    11: (0.0, 2.58526e-04, -1.09349e-06, 7.95652e-08, -1.49718e-09),
    14: (0.0, 4.06502e-04, -7.36202e-06, 6.46768e-08, -9.84586e-11),
    15: (0.0, 2.4848e-04, -5.57358e-06, 2.92518e-08, 2.76088e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (16.88, 1.1, (1.84666, 23.78)),  # 1
        (13.182, 0.2, None),
        (13.435, 3.51, (1.497, 81.54)),
        (126.489, d4, None),
        (-17.625, 0.9, (1.7859, 44.2)),  # 5
        (11.758, 2.84, (1.62004, 36.26)),
        (-15.495, 0.9, None),
        (INF, 3.55, None),  # 8: stop
        (INF, 3.45, None),
        (-81.821, 1.71, (1.52542, 55.78)),  # 10
        (-48.483, 2.37, None),
        (27.481, 3.85, (1.48749, 70.23)),
        (-21.524, d13, None),
        (-11.581, 2.19, (1.52542, 55.78)),
        (-12.965, 0.65, None),  # 15
        (-12.066, 1.5, (1.755, 52.32)),
        (309.603, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-1")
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
