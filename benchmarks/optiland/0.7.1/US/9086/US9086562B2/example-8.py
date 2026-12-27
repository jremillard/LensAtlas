"""US9086562B2/example-8: zoom lens, 13 elements, 28.84 to 72.75 mm, f/4.13 to 4.12. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d3, d12, d22, d24, d26
    1: (28.84, 4.13, 1.0, 21.082, 3.599, 7.707, 25.0),
    2: (45.5, 4.12, 18.024, 8.663, 4.516, 6.79, 32.501),
    3: (72.75, 4.12, 32.597, 1.5, 2.0, 9.306, 47.291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.5754e-05, -3.9397e-08, 5.2796e-11, -1.1079e-13),
    11: (0.0, 1.2586e-05, 9.0043e-08, -5.0154e-10, 3.7829e-12),
    13: (0.0, -1.6036e-05, -1.1676e-07, 1.2413e-09, -9.5594e-12),
    14: (0.0, -1.321e-05, -8.7171e-08, 8.5369e-10, -7.5312e-12),
    21: (0.0, -2.2995e-05, 6.6061e-08, -4.4477e-10, 8.0162e-13),
    22: (0.0, 1.3371e-05, 1.8439e-08, -1.164e-10, -3.4562e-13),
    24: (0.0, -1.1939e-06, -6.8881e-09, 2.716e-10, -1.1097e-12),
}  # fmt: skip


def rows(d3, d12, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (41.739, 2.011, (1.85505, 23.78)),  # 1
        (33.883, 9.288, (1.59489, 68.62)),
        (81.86, d3, None),
        (79.394, 0.08, (1.5529, 45)),
        (62.48, 1.2, (1.7469, 49.22)),  # 5
        (13.493, 6.594, None),
        (40.836, 0.9, (1.80932, 39.64)),
        (32.167, 0.5, None),
        (34.262, 3.164, (1.85505, 23.78)),
        (4834.575, 2.086, None),  # 10
        (-32.954, 1.157, (1.81081, 40.73)),
        (-71.45, d12, None),
        (306.838, 2.5, (1.59412, 67.02)),
        (-35.558, 2.5, None),
        (INF, 1.5, None),  # 15: stop
        (22.319, 4.0, (1.59489, 68.62)),
        (44.04, 6.166, None),
        (-55.638, 1.669, (1.91048, 31.31)),
        (24.555, 5.0, (1.56605, 60.83)),
        (89.468, 0.915, None),  # 20
        (31.013, 6.0, (1.6998, 55.46)),
        (-23.519, d22, None),
        (283.954, 2.593, (1.59412, 67.02)),
        (29.107, d24, None),
        (INF, 0.8, (1.51872, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9086562B2/example-8")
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
