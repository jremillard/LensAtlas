"""US7880974B2/embodiment-3: zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.58 to 6.1. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.58, 17.3, 3.627, 2.001),
    2: (7.99, 3.61, 5.857, 8.362, 2.314),
    3: (17.47, 6.1, 0.897, 19.833, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.37791e-03, -2.89953e-05, 2.80757e-07, -1.1514e-09),
    2: (0.0, -1.50727e-04, 9.45084e-05, -3.25e-06, 2.76119e-08),
    3: (0.0, -1.46419e-03, 5.68628e-05, -1.61015e-06, 1.8688e-08),
    4: (0.0, -9.4108e-04, 2.86502e-05, -9.85184e-07, 1.44594e-08),
    6: (0.0, -2.35983e-03, -1.99992e-04, -1.10183e-06, -3.74296e-06),
    7: (0.0, -1.09092e-03, -1.4671e-04, -1.80861e-05, -3.06098e-07),
    11: (0.0, 1.12662e-03, -7.58282e-05, 3.71295e-06, -8.08267e-08),
    12: (0.0, 2.2689e-03, -1.34052e-04, 5.66336e-06, -1.10409e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-22.529, 1.05, (1.85135, 40.1)),  # 1
        (7.314, 2.15, None),
        (8.67, 1.7, (2.00178, 19.3)),
        (15.4, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.872, 1.9, (1.61881, 63.9)),
        (-9.4, 0.283, None),
        (10.353, 1.2, (1.83481, 42.7)),
        (-18.052, 0.4, (1.71736, 29.5)),
        (3.457, d10, None),  # 10
        (28.43, 1.85, (1.61881, 63.9)),
        (-13.18, d12, None),
        (INF, 0.3, (1.51872, 64.2)),
        (INF, 0.72, None),
        (INF, 0.5, (1.51872, 64.2)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7880974B2/embodiment-3")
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
