"""US8253845B2/example-7: zoom lens, 9 elements, 5.17 to 24.37 mm, f/3.88 to 6.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17, d19
    1: (5.17, 3.88, 0.3, 9.334, 3.565, 3.163, 0.001069),
    2: (11.23, 4.6, 5.591, 3.047, 3.729, 5.575, 0.00089),
    3: (24.37, 6.02, 10.908, 0.637, 10.769, 3.2, -0.000177),
}

ASPHERES = {  # surface: K, A3, A4, ... A10
    14: (-4.87823989, 3.72886064e-04, -5.61876746e-03, -4.64166188e-03, 8.72719367e-04, -2.58331159e-04, -3.06479538e-04, 9.77868234e-05, -7.21253379e-06),
    15: (-0.71673312, 1.37004142e-03, -4.36019085e-03, 7.28158e-04, -3.88147537e-03, 1.72529574e-03, 4.16028769e-04, -5.95600076e-04, 1.59494294e-04),
}  # fmt: skip


def rows(d3, d9, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (22.0224, 0.63, (1.94595, 17.98)),  # 1
        (14.9504, 2.26, (1.83481, 42.71)),
        (-9141882.8007, d3, None),
        (326.0838, 0.54, (1.90366, 31.32)),
        (4.8815, 1.65, None),  # 5
        (15909143.7977, 0.51, (1.834, 37.16)),
        (9.4517, 0.1, None),
        (7.0135, 1.95, (1.94595, 17.98)),
        (40.6066, d9, None),
        (INF, 0.8, None),  # 10: stop
        (3.5549, 3.02, (1.618, 63.33)),
        (-12.2971, 0.62, (1.92286, 20.88)),
        (27.8463, 0.2, None),
        (5.7258, 0.89, (1.56865, 58.62)),
        (3.6062, d15, None),  # 15
        (8.9999, 1.8, (1.6391, 59.54)),
        (40.0, d17, None),
        (INF, 0.85, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8253845B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
