"""US8654450B2/table-19: zoom lens, 9 elements, 3.8 to 19 mm, f/1.8 to 2.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d17, d21
    1: (3.8, 1.8, 0.65, 12.9284, 5.0638, 3.1464),
    2: (11.4, 2.5142, 9.1709, 4.4075, 2.2871, 5.9231),
    3: (19.0, 2.7181, 12.4784, 1.1, 1.5, 6.7102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.229, -1.8796e-05, -1.7095e-07, 1.6655e-09, -1.448e-12),
    21: (10.0, 4.2222e-03, 3.1092e-04, -1.9492e-05, 9.8502e-06),
}  # fmt: skip


def rows(d8, d13, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (18.9203, 0.65, (1.8467, 23.7848)),  # 1
        (9.166, 2.8267, None),
        (INF, 5.5, (1.9229, 20.8804)),
        (INF, 0.0, None),
        (INF, 5.5, (1.9229, 20.8804)),  # 5
        (INF, 0.1, None),
        (19.9057, 2.6445, (1.6226, 58.164)),
        (-15.8959, d8, None),
        (-19.5232, 0.65, (1.883, 40.8054)),
        (11.0072, 0.8189, None),  # 10
        (-101.3319, 0.65, (1.618, 63.3959)),
        (6.8637, 1.5465, (1.9229, 20.8804)),
        (18.8729, d13, None),
        (INF, 0.35, None),  # 14: stop
        (8.7188, 2.662, (1.6584, 50.8546)),  # 15
        (-8.2818, 0.8, (1.9108, 35.25)),
        (-5629.9446, d17, None),
        (4.2746, 3.0969, (1.6063, 63.711)),
        (-49.8266, 0.796, None),
        (-12.1926, 0.8627, (1.817, 24.2)),  # 20
        (13.4082, d21, None),
        (INF, 2.12, (1.5168, 64.1983)),
        (INF, 1.6372, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8654450B2/table-19")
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
