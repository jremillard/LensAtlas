"""US7656589B2/table-31: zoom lens, 11 elements, 4.77 to 45.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d23; F/4 is assumed, no result depends on it
    1: (4.77, 4.0, 0.6, 15.149, 4.378, 2.958, 0.938306),
    2: (14.72, 4.0, 9.823, 5.664, 8.086, 5.95, 0.958648),
    3: (45.02, 4.0, 20.367, 1.27, 12.653, 2.249, 0.9471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 1.35e-04, -3.04e-06, -5.65e-08, 1.43e-09),
    7: (-1.0, -2.01e-04, -1.56e-05, 1.48e-06, -1.52e-07),
    15: (-1.0, -1.72e-03, -5.53e-05, -1.68e-05, 1.03e-06),
    20: (-1.0, -3.57e-04, 4.63e-05, -2.81e-06, 9.04e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (45.491, 0.8, (1.84666, 23.8)),  # 1
        (27.059, 3.3, (1.497, 81.6)),
        (-155.201, 0.15, None),
        (21.333, 2.3, (1.72916, 54.7)),
        (48.081, d5, None),  # 5
        (123.112, 1.0, (1.8047, 41)),
        (4.796, 3.12, None),
        (-12.815, 0.6, (1.6968, 55.5)),
        (37.957, 0.2, None),
        (16.049, 1.43, (1.92286, 20.9)),  # 10
        (-59.796, d11, None),  # 11: stop
        (INF, 0.3, None),
        (4.472, 1.889, (1.48749, 70.4)),
        (573.182, 1.375, None),
        (9.937, 1.535, (1.80359, 40.8)),  # 15
        (-35.719, 0.6, (1.84666, 23.8)),
        (5.995, d17, None),
        (10.604, 1.4, (1.48749, 70.4)),
        (52.097, d19, None),
        (19.586, 0.9, (1.51443, 63.3)),  # 20
        (97.2, 0.6, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-31")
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
