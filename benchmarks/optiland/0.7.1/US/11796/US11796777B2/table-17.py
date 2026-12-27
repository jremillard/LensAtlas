"""US11796777B2/table-17: zoom lens, 16 elements, 6.754 to 155.868 mm, f/1.65 to 4.99. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, d7, d14, d17, d20, d23, d28
    1: (6.7543, 1.6473, 0.955, 37.5228, 0.6342, 1.331, 14.7191, 9.9245),
    2: (78.2486, 4.376, 32.239, 6.2388, 0.1461, 13.646, 5.8101, 7.0067),
    3: (155.8677, 4.99, 37.1781, 1.3, 0.1, 9.5776, 13.1992, 3.7325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-10.0, 8.24372e-05, -1.57495e-06, -2.57052e-08, 3.53377e-10, -4.12094e-13),
    14: (-10.0, 1.29115e-04, -2.26299e-06, -3.45755e-09, -5.40676e-12, 2.05108e-12),
    16: (0.253877, -9.64441e-06, -2.06637e-07, 1.69045e-09, -3.20026e-12, 0.0),
    17: (3.4019, 3.83659e-05, -1.34583e-07, 1.77975e-09, -9.96365e-13, 0.0),
    24: (-3.99145, -2.12824e-05, 2.41414e-07, -4.00299e-09, 1.46678e-10, -3.05431e-12),
    25: (-1.30634, 8.47347e-05, -2.27748e-07, -9.68102e-09, 2.494e-10, -3.45085e-12),
}  # fmt: skip


def rows(d7, d14, d17, d20, d23, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (109.138, 1.1, (1.84666, 23.78)),  # 1
        (56.8734, 6.3, (1.497, 81.61)),
        (-981.7909, 0.15, None),
        (52.488, 5.05, (1.497, 81.61)),
        (335.5388, 0.15, None),  # 5
        (42.7719, 3.2, (1.6968, 55.46)),
        (75.2835, d7, None),
        (46.9493, 0.7, (1.91082, 35.25)),
        (11.6746, 3.9499, None),
        (-61.2362, 0.7, (1.90043, 37.37)),  # 10
        (14.0, 3.3, (1.98612, 16.48)),
        (341.3233, 1.1114, None),
        (-27.005, 0.8, (1.8537, 40.6)),
        (-500.0, d14, None),
        (INF, 0.6, None),  # 15: stop
        (36.525, 3.8, (1.59201, 67.02)),
        (-28.5123, d17, None),
        (15.9644, 0.6, (1.92286, 18.9)),
        (12.31, 6.0, (1.437, 95.1)),
        (-36.3815, d20, None),  # 20
        (-41.3277, 1.7, (1.95906, 17.47)),
        (-22.9298, 0.6, (1.6968, 55.46)),
        (16.5718, d23, None),
        (32.358, 4.0, (1.59201, 67.02)),
        (-13.2828, 0.1, None),  # 25
        (-34.0709, 0.6, (1.83481, 42.72)),
        (12.7747, 5.95, (1.55032, 75.5)),
        (-14.904, d28, None),
        (INF, 2.4, (1.5168, 64.2)),
        (INF, 1.6285, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11796777B2/table-17")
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
