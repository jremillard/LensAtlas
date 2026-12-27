"""US7656589B2/table-15: zoom lens, 11 elements, 4.77 to 44.8 mm. Optiland 0.7.1.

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
    1: (4.77, 4.0, 0.6, 15.217, 4.173, 3.099, 0.935045),
    2: (14.73, 4.0, 9.958, 5.633, 7.54, 6.196, 0.947298),
    3: (44.8, 4.0, 20.359, 1.15, 12.342, 2.592, 0.924657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.33e-04, -3.05e-06, -5.64e-08, 1.44e-09),
    7: (0.0, -1.8e-04, -1.65e-05, 1.51e-06, -1.49e-07),
    15: (0.0, -1.74e-03, -4.93e-05, -1.55e-05, 8.07e-07),
    20: (0.0, -3.41e-04, 4.9e-05, -2.78e-06, 8.57e-08),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (45.468, 0.8, (1.84666, 23.8)),  # 1
        (27.248, 3.3, (1.497, 81.6)),
        (-149.983, 0.15, None),
        (21.64, 2.3, (1.72916, 54.7)),
        (48.75, d5, None),  # 5
        (121.766, 1.0, (1.8047, 41)),
        (4.804, 3.12, None),
        (-12.801, 0.6, (1.6968, 55.5)),
        (38.803, 0.2, None),
        (16.009, 1.43, (1.92286, 20.9)),  # 10
        (-59.796, d11, None),  # 11: stop
        (INF, 0.3, None),
        (4.493, 1.893, (1.48749, 70.4)),
        (1005.496, 1.387, None),
        (9.936, 1.519, (1.80359, 40.8)),  # 15
        (-45.288, 0.6, (1.84666, 23.8)),
        (6.0, d17, None),
        (11.023, 1.4, (1.48749, 70.4)),
        (59.501, d19, None),
        (19.386, 0.9, (1.51443, 63.3)),  # 20
        (97.2, 0.6, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-15")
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
