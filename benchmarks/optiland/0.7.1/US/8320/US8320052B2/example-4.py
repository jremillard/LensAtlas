"""US8320052B2/example-4: zoom lens, 12 elements, 14.23 to 41.18 mm, f/3.57 to 6.14. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d18, d21
    1: (14.23, 3.57, 30.13, 2.66, 3.65),
    2: (24.18, 4.59, 15.09, 1.82, 19.64),
    3: (41.18, 6.14, 1.0, 14.92, 20.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.544, 1.42195e-07, -1.43353e-07, 1.73742e-09, -9.1369e-12, 1.69301e-14),
    10: (-0.209, 2.72061e-05, 1.27547e-07, 2.58868e-09, 2.6341e-11, 0.0),
    17: (-2.603, 7.2689e-06, -1.07693e-06, -3.21463e-08, -3.37906e-11, 0.0),
    18: (9.831, 7.38728e-05, 2.37049e-07, -3.23747e-08, 2.7859e-10, 0.0),
    21: (0.0, 9.75011e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (78.5, 1.85, (1.7725, 49.6)),  # 1
        (23.518, 3.43, None),
        (132.555, 2.0, (1.58313, 59.38)),
        (15.816, 9.06, None),
        (29.353, 2.5, (1.84666, 23.78)),  # 5
        (52.958, d6, None),
        (53.976, 3.86, (1.883, 40.76)),
        (-88.146, 1.6, None),
        (INF, 0.9, None),  # 9: stop
        (11.857, 4.0, (1.497, 81.54)),  # 10
        (1107.663, 1.0, (1.91082, 35.25)),
        (19.524, 2.62, None),
        (121.265, 1.0, (1.5927, 35.31)),
        (13.881, 0.4, None),
        (10.534, 4.0, (1.51742, 52.43)),  # 15
        (14.494, 0.69, None),
        (13.084, 6.32, (1.497, 81.61)),
        (464.994, d18, None),
        (88.09, 1.0, (1.834, 37.16)),
        (26.836, 0.4, (1.63387, 23.38)),  # 20
        (34.866, d21, None),
        (-211.481, 2.9, (1.7859, 44.2)),
        (-35.144, 10.0, None),
        (INF, 4.8, (1.51633, 64.14)),
        (INF, 1.5, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8320052B2/example-4")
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
