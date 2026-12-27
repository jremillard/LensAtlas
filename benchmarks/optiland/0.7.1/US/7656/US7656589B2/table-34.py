"""US7656589B2/table-34: zoom lens, 12 elements, 4.78 to 45.22 mm. Optiland 0.7.1.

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
    1: (4.78, 4.0, 0.6, 16.003, 3.177, 4.313, 0.933057),
    2: (14.73, 4.0, 7.693, 4.983, 9.271, 9.471, 0.937117),
    3: (45.22, 4.0, 20.326, 1.15, 12.094, 6.349, 0.930308),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 2.94e-05, -5.88e-07, -7.06e-09, 3.19e-10),
    7: (-1.0, -3.61e-04, -2.16e-05, 1.21e-06, -9.26e-08),
    15: (-1.0, -1.31e-03, -3e-05, -9.17e-06, 6.26e-07),
    22: (-1.0, 9.57e-04, -1.04e-04, 6.34e-06, -1.55e-07),
}  # fmt: skip


def rows(d5, d11, d17, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (45.924, 0.9, (1.84666, 23.8)),  # 1
        (27.049, 3.3, (1.497, 81.6)),
        (-164.464, 0.15, None),
        (21.389, 2.341, (1.72916, 54.7)),
        (49.394, d5, None),  # 5
        (163.907, 1.0, (1.8047, 41)),
        (4.838, 3.23, None),
        (-10.207, 0.6, (1.6968, 55.5)),
        (138.636, 0.282, None),
        (21.331, 1.43, (1.92286, 20.9)),  # 10
        (-34.11, d11, None),  # 11: stop
        (INF, 0.3, None),
        (4.948, 2.027, (1.48749, 70.4)),
        (324.565, 1.638, None),
        (13.243, 1.343, (1.80359, 40.8)),  # 15
        (-97.629, 0.6, (1.84666, 23.8)),
        (7.718, d17, None),
        (15.068, 1.9, (1.48749, 70.4)),
        (-16.695, 0.67, (1.84666, 23.8)),
        (-25.409, d20, None),  # 20
        (-532.456, 0.94, (1.51443, 63.3)),
        (-24.259, 1.188, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-34")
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
