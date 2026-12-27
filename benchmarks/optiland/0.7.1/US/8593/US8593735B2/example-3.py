"""US8593735B2/example-3: zoom lens, 11 elements, 4.46 to 53.49 mm, f/3.21 to 6.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d17, d19
    1: (4.46, 3.21, 0.25, 10.83, 2.8, 3.22),
    2: (13.64, 5.54, 6.45, 5.11, 11.81, 2.19),
    3: (53.49, 6.48, 19.08, 0.5, 15.02, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (-0.689, 2.51117e-04, -4.76981e-06, 0.0),
    17: (0.0, 3.38109e-03, 3.68615e-04, 4.46073e-05),
}  # fmt: skip


def rows(d5, d12, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (30.361, 0.6, (1.84666, 23.78)),  # 1
        (17.252, 1.92, (1.72916, 54.68)),
        (78.61, 0.1, None),
        (27.023, 1.36, (1.816, 46.62)),
        (69.43, d5, None),  # 5
        (66.914, 0.3, (1.883, 40.76)),
        (5.025, 2.43, None),
        (-18.682, 0.3, (1.816, 46.62)),
        (11.187, 1.04, (1.84666, 23.78)),
        (24.622, 0.1, None),  # 10
        (10.341, 1.14, (1.92286, 18.9)),
        (32.001, d12, None),
        (INF, -0.2, None),  # 13: stop
        (3.967, 1.93, (1.58313, 59.38)),
        (-19.639, 0.1, None),  # 15
        (9.443, 2.2, (2.10223, 16.77)),
        (4.128, d17, None),
        (-616.728, 1.8, (1.52542, 55.78)),
        (-9.231, d19, None),
        (-10.0, 0.8, (1.52542, 55.78)),  # 20
        (-10.0, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8593735B2/example-3")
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
