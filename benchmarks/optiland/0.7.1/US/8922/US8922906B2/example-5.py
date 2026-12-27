"""US8922906B2/example-5: zoom lens, 25 elements, 29.828 to 77.851 mm, f/2.65 to 2.66. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, d16, d23, d25
    1: (29.828, 2.65, 0.999, 59.162, 5.567),
    2: (53.094, 2.65, 40.12, 17.893, 7.715),
    3: (77.851, 2.66, 60.684, 3.603, 1.441),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    17: (0.0, 4.75801e-07, 4.2122111e-09, -5.7548324e-11, 4.948145e-13, -2.5957294e-15, 8.3158826e-18, -1.580624e-20, 1.6302431e-23, -6.9836702e-27),
}  # fmt: skip


def rows(d16, d23, d25):
    """Surfaces 1 to 49: radius, thickness, (index, Abbe number)."""
    return [
        (130.511, 4.001, (1.788, 47.37)),  # 1
        (41.342, 16.247, None),
        (-78.03, 1.899, (1.816, 46.62)),
        (305.479, 0.299, None),
        (99.255, 7.524, (1.80519, 25.46)),  # 5
        (-309.49, 1.998, None),
        (280.172, 2.889, (1.6727, 32.1)),
        (88.547, 10.013, (1.618, 63.33)),
        (-127.562, 17.343, None),
        (-164.905, 2.019, (1.8061, 33.27)),  # 10
        (68.704, 8.722, (1.497, 81.54)),
        (-225.344, 0.814, None),
        (151.867, 8.259, (1.618, 63.33)),
        (-93.609, 0.119, None),
        (103.593, 3.332, (1.8061, 33.27)),  # 15
        (286.89, d16, None),
        (71.783, 2.999, (1.74, 28.3)),
        (31.197, 6.725, None),
        (-104.276, 1.509, (1.43875, 94.93)),
        (36.587, 5.548, (1.80519, 25.46)),  # 20
        (-3851.643, 3.754, None),
        (-49.311, 0.999, (1.7552, 27.51)),
        (-109.278, d23, None),
        (-57.284, 0.999, (1.43875, 94.93)),
        (-556.066, d25, None),  # 25
        (INF, 2.855, None),  # 26: stop
        (312.916, 3.32, (1.62041, 60.29)),
        (-93.127, 0.119, None),
        (40.941, 4.523, (1.84139, 24.56)),
        (318.105, 0.119, None),  # 30
        (37.495, 8.328, (1.43875, 94.93)),
        (-76.941, 3.001, (1.883, 40.76)),
        (32.522, 0.761, None),
        (27.359, 9.824, (1.497, 81.54)),
        (-60.698, 0.434, None),  # 35
        (61.206, 1.056, (1.84666, 23.78)),
        (16.306, 6.448, (1.58913, 61.14)),
        (-693.358, 1.85, None),
        (-38.542, 1.209, (1.65412, 39.68)),
        (20.133, 10.303, (1.51633, 64.14)),  # 40
        (-20.133, 0.424, None),
        (-18.826, 0.999, (1.53172, 48.84)),
        (34.141, 5.098, None),
        (52.224, 4.798, (1.84139, 24.56)),
        (-90.27, 5.89, None),  # 45
        (INF, 2.0, (1.51632, 64)),
        (INF, 10.0, None),
        (INF, 2.49, (1.51632, 64)),
        (INF, 19.874, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922906B2/example-5")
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
