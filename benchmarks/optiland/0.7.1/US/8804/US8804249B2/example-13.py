"""US8804249B2/example-13: zoom lens, 9 elements, 5.05 to 19.43 mm, f/2 to 2.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d15, d17
    1: (5.05, 2.0, 0.3, 19.42, 5.61, 3.0),
    2: (9.89, 2.41, 6.91, 7.87, 7.09, 5.0),
    3: (19.43, 2.99, 15.1, 1.45, 10.68, 7.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -2.92208e-04, -4.61047e-06, -7.55152e-08),
    11: (0.0, 1.13948e-04, -3.51648e-06, 0.0),
    16: (0.0, -1.69962e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d8, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (42.186, 2.07, (1.497, 81.54)),  # 1
        (-87.337, d2, None),
        (-4069.895, 0.7, (1.883, 40.76)),
        (8.235, 3.69, None),
        (-23.719, 0.6, (1.883, 40.76)),  # 5
        (394.297, 0.2, None),
        (22.297, 1.59, (1.92286, 18.9)),
        (-183.777, d8, None),
        (INF, 0.1, None),  # 9: stop
        (7.434, 2.22, (1.58313, 59.38)),  # 10
        (-30.784, 0.1, None),
        (8.159, 2.15, (1.883, 40.76)),
        (-42.052, 0.01, (1.56384, 60.67)),
        (-42.052, 0.6, (1.80518, 25.42)),
        (4.407, d15, None),  # 15
        (8.807, 1.8, (1.52542, 55.78)),
        (43.392, d17, None),
        (INF, 0.3, (1.54771, 62.9)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-13")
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
