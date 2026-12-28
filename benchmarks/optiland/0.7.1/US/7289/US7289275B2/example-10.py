"""US7289275B2/example-10: zoom lens, 7 elements, 4.69 to 21.6 mm, f/2.56 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (4.69, 2.56, 20.33, 4.02, 4.33),
    2: (21.6, 5.97, 1.8, 26.52, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.57269, 9.31352e-04, -9.32116e-07, 1.10249e-08, 3.97985e-10),
    8: (-0.17787, 5.38565e-05, 2.46566e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (28.278, 1.8, (1.882997, 40.8)),  # 1
        (5.123, 2.84, None),
        (9.485, 1.75, (1.92286, 18.9)),
        (16.168, d4, None),
        (INF, 0.4, None),  # 5: stop
        (13.007, 1.5, (1.693501, 53.2)),
        (690.521, 0.1, None),
        (6.185, 2.25, (1.696797, 55.5)),
        (-18.336, 1.6, (1.901355, 31.6)),
        (5.092, 0.81, None),  # 10
        (23.853, 1.3, (1.719995, 50.2)),
        (-17.457, d12, None),
        (18.33, 1.6, (1.48749, 70.2)),
        (-36.938, d14, None),
        (INF, 1.0, (1.51633, 64.1)),  # 15
        (INF, 0.500551, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7289275B2/example-10")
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
