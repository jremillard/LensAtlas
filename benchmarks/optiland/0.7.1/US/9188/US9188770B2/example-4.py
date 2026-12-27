"""US9188770B2/example-4: zoom lens, 11 elements, 5.23 to 62.92 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19, d21
    1: (5.23, 2.85, 0.3, 37.01, 2.01, 2.96, 4.47),
    2: (18.12, 2.85, 16.56, 12.75, 5.11, 5.25, 3.29),
    3: (62.92, 2.85, 31.09, 1.65, 7.54, 8.42, 0.55),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 3.37875e-06, -1.49575e-09),
    6: (0.0, 1.24551e-05, 8.70362e-08),
    11: (0.0, -4.07065e-05, 0.0),
    12: (0.0, 1.24748e-04, 0.0),
    20: (0.0, -1.46734e-04, 0.0),
    21: (0.0, 8.52527e-05, -4.72599e-06),
}  # fmt: skip


def rows(d3, d9, d17, d19, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (28.506, 0.8, (1.84666, 23.78)),  # 1
        (23.303, 6.0, (1.497, 81.54)),
        (-204.148, d3, None),
        (756.69, 0.4, (1.883, 40.76)),
        (10.501, 4.5, None),  # 5
        (-32.838, 0.4, (1.7432, 49.34)),
        (28.837, 0.1, None),
        (20.002, 2.1, (1.94595, 17.98)),
        (115.191, d9, None),
        (INF, 0.8, None),  # 10: stop
        (10.793, 3.1, (1.7432, 49.34)),
        (-116.505, 0.15, None),
        (11.023, 1.75, (1.51633, 64.14)),
        (21.086, 0.45, (1.8081, 22.76)),
        (7.46, 1.6, None),  # 15
        (14.808, 2.8, (1.497, 81.54)),
        (-17.892, d17, None),
        (-106.972, 0.45, (1.51633, 64.14)),
        (6.455, d19, None),
        (27.027, 3.3, (1.497, 81.54)),  # 20
        (-11.885, d21, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9188770B2/example-4")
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
