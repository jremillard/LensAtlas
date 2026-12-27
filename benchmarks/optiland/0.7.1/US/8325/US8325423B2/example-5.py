"""US8325423B2/example-5: zoom lens, 11 elements, 6.05 to 18.74 mm, f/1.85 to 2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d19, d21
    1: (6.05, 1.85, 0.85, 21.1, 4.43, 3.66),
    2: (12.7, 2.2, 7.94, 6.57, 7.4, 5.5),
    3: (23.48, 2.64, 16.1, 1.91, 13.88, 3.99),
    4: (8.21, 1.96, 3.52, 13.58, 4.94, 4.69),
    5: (18.74, 2.45, 12.82, 2.68, 10.64, 5.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.34305e-04, -3.35475e-08, 2.12158e-08, -3.98495e-10),
    7: (0.0, -2.72863e-04, 1.41606e-08, 7.26216e-09, -2.57845e-10),
    11: (0.0, -2.26557e-05, 3.87409e-08, 0.0, 0.0),
    12: (0.0, 1.03062e-04, 0.0, 0.0, 0.0),
    19: (0.0, 1.10738e-04, 1.58748e-07, 0.0, 0.0),
    20: (0.0, 4.4325e-06, 1.78804e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (32.479, 1.0, (1.94595, 17.98)),  # 1
        (24.92, 3.63, (1.816, 46.62)),
        (181.444, d3, None),
        (82.126, 1.0, (1.883, 40.76)),
        (8.608, 3.75, None),  # 5
        (-461.718, 0.8, (1.58313, 59.38)),
        (14.319, 2.8, None),
        (25.709, 1.61, (1.92286, 20.88)),
        (444.29, d9, None),
        (INF, 0.5, None),  # 10: stop
        (11.65, 2.65, (1.7432, 49.34)),
        (-64.594, 0.0, None),
        (INF, 0.1, None),
        (7.535, 2.52, (1.497, 81.54)),
        (18.245, 0.6, (1.7552, 27.51)),  # 15
        (5.784, 2.09, None),
        (-26.961, 0.59, (1.84666, 23.78)),
        (75.476, 1.92, (1.497, 81.54)),
        (-10.082, d19, None),
        (12.332, 2.3, (1.58313, 59.38)),  # 20
        (49.198, d21, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8325423B2/example-5")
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
