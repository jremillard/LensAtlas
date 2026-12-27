"""US10031322B2/example-6: zoom lens, 6 elements, 5.38 to 13.45 mm, f/3.04 to 4.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d7, d11, d13, d15
    1: (5.38001, 3.0358, 11.53527, 2.10162, 3.9682, 1.75491),
    2: (8.50001, 3.8702, 6.1529, 2.49863, 9.09478, 1.61369),
    3: (13.45001, 4.5606, 0.5, 3.6843, 10.56416, 4.61155),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.6048e-04, -3.2365e-06, 2.2913e-08, 0.0),
    9: (0.0, -3.0615e-04, -2.033e-06, -1.0403e-07, 0.0),
    13: (-3.5241, 1.8328e-03, -1.6164e-05, 3.5495e-06, -1.241e-07),
}  # fmt: skip


def rows(d7, d11, d13, d15):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (49.3427, 2.0, (1.84666, 23.78)),  # 1
        (-115.4656, 0.4, None),
        (-52.5304, 1.0, (1.6935, 53.21)),
        (5.8428, 1.8, None),
        (INF, 4.0, (1.56883, 56.36)),  # 5
        (INF, 3.8, (1.56883, 56.36)),
        (INF, d7, None),
        (INF, 0.6, None),  # 8: stop
        (8.0295, 2.8, (1.6935, 53.21)),
        (-5.9145, 0.8, (1.8044, 39.59)),  # 10
        (-12.364, d11, None),
        (26.8805, 0.8, (1.84666, 23.78)),
        (7.1849, d13, None),
        (10.7803, 3.1, (1.48749, 70.23)),
        (-52.9481, d15, None),  # 15
        (INF, 1.5, (1.51633, 64.14)),
        (INF, 1.44, (1.54771, 62.84)),
        (INF, 0.8, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10031322B2/example-6")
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
