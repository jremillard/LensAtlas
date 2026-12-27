"""US7656589B2/table-24: zoom lens, 12 elements, 4.78 to 45.18 mm. Optiland 0.7.1.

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
    1: (4.78, 4.0, 0.65, 15.893, 4.335, 3.289, 0.909566),
    2: (14.72, 4.0, 8.144, 4.673, 8.685, 8.897, 0.919299),
    3: (45.18, 4.0, 20.363, 1.15, 12.257, 5.385, 0.917304),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.9e-05, -5.46e-07, -6.32e-09, 2.94e-10),
    7: (-1.0, -3.63e-04, -2.27e-05, 1.26e-06, -9.26e-08),
    15: (-1.0, -1.3e-03, -3.51e-05, -8.43e-06, 5.96e-07),
    22: (-1.0, 9.93e-04, -1.04e-04, 6.47e-06, -1.61e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (45.739, 0.9, (1.84666, 23.8)),  # 1
        (26.938, 3.3, (1.497, 81.6)),
        (-162.75, 0.15, None),
        (21.217, 2.487, (1.72916, 54.7)),
        (48.287, d5, None),  # 5
        (169.698, 1.0, (1.8047, 41)),
        (4.837, 3.4, None),
        (-9.955, 0.7, (1.6968, 55.5)),
        (159.199, 0.282, None),
        (22.962, 1.5, (1.92286, 20.9)),  # 10
        (-33.053, d11, None),  # 11: stop
        (INF, 0.3, None),
        (4.96, 1.963, (1.48749, 70.4)),
        (628.529, 1.684, None),
        (13.124, 1.325, (1.80359, 40.8)),  # 15
        (-104.389, 0.6, (1.84666, 23.8)),
        (7.829, d17, None),
        (14.496, 2.4, (1.48749, 70.4)),
        (-15.887, 0.67, (1.84666, 23.8)),
        (-25.725, d20, None),  # 20
        (-60.551, 0.924, (1.51443, 63.3)),
        (-18.498, 1.188, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-24")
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
