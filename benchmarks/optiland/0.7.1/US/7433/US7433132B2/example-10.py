"""US7433132B2/example-10: zoom lens, 9 elements, 6.63 to 44.36 mm, f/3.45 to 4.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d15, d17
    1: (6.63, 3.45, 0.27, 12.65, 5.69, 5.17),
    2: (16.65, 4.69, 5.4, 7.15, 12.69, 5.1),
    3: (44.36, 4.74, 11.68, 1.74, 13.85, 2.96),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.00437e-05, -3.0152e-08, -5.50854e-10, 3.81914e-12),
    4: (0.0, -1.2283e-05, 3.19778e-06, 1.49784e-08, -1.44514e-09),
    5: (-0.836, 1.95528e-04, 1.69233e-05, 1.70976e-08, 1.78784e-08),
    11: (-3.831, 1.95133e-03, -6.49873e-05, 2.66321e-06, -9.19166e-08),
    12: (0.0, 4.30798e-04, 1.52421e-07, 1.09883e-06, -9.2134e-08),
    16: (0.0, 5.94648e-05, 1.25383e-05, -6.35142e-07, 1.34623e-08),
}  # fmt: skip


def rows(d3, d9, d15, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (15.981, 0.8, (1.94595, 17.98)),  # 1
        (13.053, 3.75, (1.59201, 67.07)),
        (-66.14, d3, None),
        (-100.665, 0.9, (1.83481, 42.71)),
        (7.729, 2.13, None),  # 5
        (-16.155, 0.7, (1.883, 40.76)),
        (11.324, 0.2, None),
        (10.621, 1.87, (1.94595, 17.98)),
        (2576.77, d9, None),
        (INF, 0.0, None),  # 10: stop
        (5.669, 2.88, (1.497, 81.54)),
        (-14.592, 0.1, None),
        (6.99, 1.57, (1.762, 40.1)),
        (-856.715, 0.41, (1.74, 28.3)),
        (3.868, d15, None),  # 15
        (22.699, 1.8, (1.7432, 49.34)),
        (-62.571, d17, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7433132B2/example-10")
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
