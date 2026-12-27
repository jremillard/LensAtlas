"""US7656589B2/table-43: zoom lens, 12 elements, 4.78 to 45.97 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d20, d24; F/4 is assumed, no result depends on it
    1: (4.78, 4.0, 0.766, 15.03, 3.631, 3.634, 0.879207),
    2: (23.0, 4.0, 13.812, 2.654, 8.446, 9.934, 0.884587),
    3: (45.97, 4.0, 20.16, 0.8, 12.882, 5.52, 0.893228),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 5.48e-05, 0.0, 0.0, 0.0),
    7: (-1.0, -4.22e-04, -1.54e-05, 1.08e-06, -7.3e-08),
    15: (-1.0, -1.18e-03, -1.78e-05, -6.66e-06, 3.1e-07),
    22: (-1.0, 1.29e-03, -1.26e-04, 6.93e-06, -1.52e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (44.247, 0.9, (1.84666, 23.8)),  # 1
        (26.516, 3.57, (1.497, 81.6)),
        (-190.502, 0.15, None),
        (21.013, 2.62, (1.72916, 54.7)),
        (47.607, d5, None),  # 5
        (INF, 1.0, (1.8047, 41)),
        (4.853, 3.478, None),
        (-9.469, 0.7, (1.64, 60.2)),
        (134.781, 0.282, None),
        (23.257, 1.64, (1.92286, 20.9)),  # 10
        (-33.553, d11, None),  # 11: stop
        (INF, 0.3, None),
        (5.238, 2.123, (1.497, 81.6)),
        (2000.0, 1.683, None),
        (12.868, 1.5, (1.80359, 40.8)),  # 15
        (-500.0, 0.6, (1.84666, 23.8)),
        (7.963, d17, None),
        (14.67, 2.4, (1.48749, 70.4)),
        (-15.86, 0.67, (1.84666, 23.8)),
        (-26.034, d20, None),  # 20
        (-65.328, 1.064, (1.5168, 64.2)),
        (-15.959, 1.188, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-43")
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
