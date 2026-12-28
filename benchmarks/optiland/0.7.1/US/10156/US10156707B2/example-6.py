"""US10156707B2/example-6: zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.85 to 6.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (4.63, 3.85, 42.54, 0.399, 9.9, 5.0, 3.109),
    2: (12.5, 5.92, 18.765, 3.659, 3.596, 10.68, 4.791),
    3: (34.92, 6.73, 6.785, 12.02, 0.491, 13.65, 4.557),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 1.57e-05, -8.08e-09, 0.0),
    6: (0.0, -1.37e-03, -3.37e-05, 6.99e-06),
    7: (0.0, -1.74e-03, 7.85e-06, 5.39e-06),
    11: (0.0, -6.93e-04, 0.0, 0.0),
    12: (0.0, 8.4e-04, 1.58e-04, 0.0),
    14: (0.0, 5.99e-03, 3.98e-04, 8.84e-05),
    15: (0.0, 2e-04, 8.51e-06, -1.43e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (14.3242, 0.4, (1.8467, 23.8)),  # 1
        (10.6, 2.3, (1.6226, 58.19)),
        (-460.2854, d3, None),
        (-80.0, 0.3, (1.8348, 42.73)),
        (4.6243, 1.9, None),  # 5
        (-45.0, 0.6, (1.5311, 55.9)),
        (9.1, 0.2, None),
        (8.0835, 1.0, (1.946, 17.98)),
        (19.0, d9, None),
        (INF, 0.2, None),  # 10: stop
        (3.5396, 1.8, (1.5891, 61.24)),
        (-11.1147, 0.3, None),
        (-48.5, 1.1, (1.6355, 23.89)),
        (5.4114, d14, None),
        (20.5, 1.4, (1.5311, 55.9)),  # 15
        (-43.0, d16, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10156707B2/example-6")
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
