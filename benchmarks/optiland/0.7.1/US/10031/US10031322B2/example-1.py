"""US10031322B2/example-1: zoom lens, 9 elements, 4.59 to 13.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, d5, d8, d13, d15; F/4 is assumed, no result depends on it
    1: (4.59, 4.0, 12.93741, 2.61607, 1.09671, 1.00016),
    2: (8.95, 4.0, 5.34873, 2.85689, 5.22639, 4.21405),
    3: (13.23, 4.0, 2.0, 0.5, 10.38165, 4.71724),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0195, 5.4111e-04, 2.1984e-08, 4.5957e-07, -1.0754e-08),
    7: (5.8821, -2.7575e-04, 5.8194e-06, -7.9649e-07, 3.4848e-08),
    15: (-3.6043, 2.615e-03, -8.5623e-06, -2.8972e-06, 1.5174e-07),
    17: (0.8882, 1.114e-03, -8.5962e-06, 3.9677e-07, 3.1086e-08),
}  # fmt: skip


def rows(d5, d8, d13, d15):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-26.8147, 3.8, (1.734, 51.47)),  # 1
        (INF, 3.2, (1.734, 51.47)),
        (6.2254, 1.7202, None),
        (424.9864, 2.4297, (1.84666, 23.78)),
        (-48.1247, d5, None),  # 5
        (INF, 0.5, None),  # 6: stop
        (17.8731, 2.0, (1.58913, 61.26)),
        (-16.6911, d8, None),
        (7.9903, 6.2379, (1.48749, 70.23)),
        (-14.7007, 0.8488, (1.84666, 23.78)),  # 10
        (7.0178, 1.1903, None),
        (11.2307, 1.6307, (1.84666, 23.78)),
        (-24.54, d13, None),
        (18.1763, 0.5, (1.84666, 23.78)),
        (5.911, d15, None),  # 15
        (14.1876, 3.0, (1.58913, 61.26)),
        (-7.1178, 0.5006, None),
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.8, (1.54771, 62.84)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.1914, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10031322B2/example-1")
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
