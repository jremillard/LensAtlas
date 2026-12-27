"""US7423810B2/embodiment-7: zoom lens, 10 elements, 5.75 to 44.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d10, d16, d19, d21; F/4 is assumed, no result depends on it
    1: (5.75, 4.0, 0.8, 27.0, 1.0, 5.182, 1.097281),
    2: (16.0, 4.0, 8.798, 12.033, 17.476, 3.645, 1.088057),
    3: (44.96, 4.0, 16.0, 1.4, 31.563, 0.302, 1.124316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 7.58e-05, -2.5e-07, 1.74e-08, -6.65e-11),
    14: (0.0, -4.04e-04, -2.77e-05, 2.59e-06, -1.29e-07),
    17: (0.0, 9.18e-05, 1.05e-06, -6.3e-08, 1.75e-09),
}  # fmt: skip


def rows(d3, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (28.52, 1.0, (1.84666, 23.8)),  # 1
        (19.173, 4.869, (1.72916, 54.7)),
        (-2428.619, d3, None),
        (82.032, 1.0, (1.834, 37.3)),
        (7.667, 4.028, None),  # 5
        (INF, 11.0, (1.84666, 23.8)),
        (INF, 0.142, None),
        (-64.776, 0.8, (1.8047, 41)),
        (49.407, 2.66, (1.84666, 23.8)),
        (-39.57, d10, None),  # 10: stop
        (INF, 0.9, None),
        (7.092, 1.8, (1.72916, 54.7)),
        (23.006, 1.619, None),
        (9.165, 1.9, (1.66547, 55.2)),
        (11.933, 0.7, (1.84666, 23.8)),  # 15
        (5.076, d16, None),
        (8.796, 2.907, (1.66547, 55.2)),
        (-13.243, 0.8, (1.7552, 27.5)),
        (59.414, d19, None),
        (INF, 2.1, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7423810B2/embodiment-7")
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
