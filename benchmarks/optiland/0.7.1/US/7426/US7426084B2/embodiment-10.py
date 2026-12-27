"""US7426084B2/embodiment-10: zoom lens, 10 elements, 5.74 to 32.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d3, d11, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.74, 4.0, 0.8, 22.523, 3.989, 5.253, 1.106253),
    2: (13.76, 4.0, 10.5, 14.021, 14.766, 2.933, 1.048853),
    3: (32.95, 4.0, 14.012, 1.4, 28.645, 1.722, 1.125447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -4.78e-05, 8.51e-07, -3.42e-08, 5.39e-10),
    15: (0.0, -4.2e-04, 1.41e-05, -4.43e-06, 2.49e-07),
    18: (0.0, 6.57e-05, 9.97e-06, -6.71e-07, 1.7e-08),
}  # fmt: skip


def rows(d3, d11, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (30.146, 1.0, (1.84666, 23.8)),  # 1
        (24.093, 3.822, (1.72916, 54.7)),
        (847.959, d3, None),
        (65.932, 1.0, (1.834, 37.3)),
        (8.435, 3.723, None),  # 5
        (-70.264, 11.0, (1.58913, 61.3)),
        (-101.023, 0.328, None),
        (-40.497, 0.8, (1.8047, 41)),
        (23.976, 0.792, None),
        (26.632, 2.3, (1.84666, 23.8)),  # 10
        (-46.328, d11, None),  # 11: stop
        (INF, 0.9, None),
        (7.71, 1.8, (1.72916, 54.7)),
        (45.669, 1.619, None),
        (8.006, 1.9, (1.66547, 55.2)),  # 15
        (28.942, 0.7, (1.84666, 23.8)),
        (4.869, d17, None),
        (10.544, 1.756, (1.66547, 55.2)),
        (139.806, d19, None),
        (INF, 2.1, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426084B2/embodiment-10")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
