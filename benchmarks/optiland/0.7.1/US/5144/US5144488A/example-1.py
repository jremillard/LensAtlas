"""US5144488A/example-1: zoom lens, 14 elements, 36.3 to 131.7 mm, f/4 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d24, d27
    1: (36.3, 4.0, 2.49, 19.4, 4.46, 47.0884),
    2: (70.58, 4.9, 14.47, 9.77, 15.62, 47.079),
    3: (131.7, 5.6, 24.51, 1.86, 25.77, 47.1643),
}

ASPHERES = {  # surface: conic constant, A4, A6
    24: (0.0, 2.29113e-05, 1.08793e-08),
}


def rows(d5, d13, d24, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (191.67, 2.4, (1.80518, 25.4)),  # 1
        (58.88, 7.0, (1.60311, 60.7)),
        (-177.75, 0.12, None),
        (37.51, 4.4, (1.60311, 60.7)),
        (101.06, d5, None),  # 5
        (77.15, 1.25, (1.7725, 49.6)),
        (14.7, 5.15, None),
        (-41.39, 1.0, (1.804, 46.6)),
        (54.44, 0.5, None),
        (28.05, 4.0, (1.80518, 25.4)),  # 10
        (-46.42, 1.1, None),
        (-22.56, 1.0, (1.7725, 49.6)),
        (-103.61, d13, None),
        (INF, 1.0, None),  # 14: stop
        (28.24, 3.6, (1.55962, 61.2)),  # 15
        (-325.6, 0.15, None),
        (21.64, 3.3, (1.51633, 64.1)),
        (102.66, 0.4, None),
        (31.71, 5.31, (1.51633, 64.1)),
        (56.7, 0.8, None),  # 20
        (-2154.79, 2.0, (1.84666, 23.9)),
        (14.72, 1.25, None),
        (19.4, 4.0, (1.64769, 33.8)),
        (-62, d24, None),
        (-23.73, 1.1, (1.7859, 44.2)),  # 25
        (624.35, 4.6, (1.53256, 45.9)),
        (-20.14, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5144488A/example-1")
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
