"""US10031322B2/example-9: zoom lens, 9 elements, 5.522 to 15.981 mm, f/2.48 to 4.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d12, d19
    1: (5.52179, 2.477, 17.73448, 1.2, 2.603),
    2: (7.96811, 2.9873, 10.81643, 3.8, 5.58623),
    3: (15.98093, 4.5, 2.0, 3.5, 15.86209),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -6.9423e-05, 1.9216e-07, -2.3395e-08),
    13: (0.0, -2.1881e-04, -2.0288e-06, 7.6472e-10),
    20: (0.0, -1.0095e-03, 3.4022e-05, -1.7165e-07),
}  # fmt: skip


def rows(d9, d12, d19):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (21.2658, 1.0, (1.741, 52.64)),  # 1
        (8.6245, 3.3711, None),
        (INF, 5.84, (1.804, 46.57)),
        (INF, 5.4952, (1.804, 46.57)),
        (INF, 0.3221, None),  # 5
        (300.0, 1.0, (1.7432, 49.34)),
        (15.3314, 0.5979, None),
        (15.8974, 1.4903, (1.84666, 23.78)),
        (43.0822, d9, None),
        (INF, 0.6, None),  # 10: stop
        (63.9771, 1.3913, (1.618, 63.33)),
        (-23.238, d12, None),
        (7.9674, 2.3478, (1.48749, 70.23)),
        (-68.3182, 0.1, None),
        (24.3652, 3.3012, (1.84666, 23.78)),  # 15
        (7.788, 0.2484, None),
        (9.2912, 2.1349, (1.72916, 54.68)),
        (-19.4929, 0.7, (1.53172, 48.84)),
        (5.2999, d19, None),
        (-22.5496, 2.5068, (1.58913, 61.14)),  # 20
        (-6.5395, 1.0, None),
        (INF, 1.5, (1.51633, 64.14)),
        (INF, 1.44, (1.54771, 62.84)),
        (INF, 0.8, None),
        (INF, 0.8, (1.51633, 64.14)),  # 25
        (INF, 1.0894, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10031322B2/example-9")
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
