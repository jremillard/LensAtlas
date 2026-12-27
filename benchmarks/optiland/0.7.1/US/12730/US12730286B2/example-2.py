"""US12730286B2/example-2: zoom lens, 19 elements, 18.53 to 81.99 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d7, d14, d20, d25, d29, d33
    1: (18.53, 2.91, 75.52, 19.62, 1.01, 23.66, 1.93, 2.2, 1.0),
    2: (27.07, 2.91, 42.25, 16.04, 4.59, 19.22, 1.5, 7.08, 1.5),
    3: (81.99, 2.91, 4.72, -2.72, 23.35, 1.49, 5.51, 20.78, 6.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -9.50512e-07, 1.79155e-09, -1.97128e-12, 1.43697e-15, -5.96668e-19, 1.09118e-22),
    2: (-0.0416769, -3.94965e-06, -7.28831e-11, -1.38245e-12, -1.039e-15, 1.33767e-18, -1.50434e-21),
    8: (0.0, -2.71826e-06, -1.51804e-09, 2.54633e-12, -3.26838e-15, 3.1133e-18, 0.0),
    9: (0.0, 1.54308e-06, -1.23292e-09, 6.54387e-13, -9.9861e-16, 1.82324e-18, 0.0),
    26: (0.0, -3.97671e-07, -1.43026e-10, -3.39618e-12, 6.90881e-14, -1.11857e-16, 0.0),
    30: (0.0, -4.58114e-06, 4.75662e-09, 5.58946e-11, -2.52257e-13, 3.34546e-16, 0.0),
    31: (0.0, 3.26579e-07, 2.19767e-09, 4.65083e-11, -1.78575e-13, 2.00668e-16, 0.0),
}  # fmt: skip


def rows(d6, d7, d14, d20, d25, d29, d33):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (1481.982, 2.8, (1.61881, 63.9)),  # 1
        (32.472, 16.41, None),
        (-87.899, 1.93, (1.59282, 68.6)),
        (290.632, 0.15, None),
        (94.0, 2.56, (2.001, 29.1)),  # 5
        (153.396, d6, None),
        (INF, d7, None),
        (54.092, 7.72, (1.43875, 94.7)),
        (-174.95, 0.15, None),
        (136.197, 1.65, (1.92286, 20.9)),  # 10
        (57.312, 8.41, (1.59282, 68.6)),
        (-124.631, 0.15, None),
        (89.754, 6.49, (1.76385, 48.5)),
        (-127.22, d14, None),
        (INF, 2.14, None),  # 15: stop
        (-701.038, 0.9, (1.91082, 35.2)),
        (49.509, 4.12, None),
        (-56.142, 0.9, (1.59282, 68.6)),
        (37.069, 3.63, (1.94594, 18)),
        (192.263, d20, None),  # 20
        (73.173, 0.95, (1.92286, 20.9)),
        (27.33, 8.84, (1.59282, 68.6)),
        (-58.806, 0.15, None),
        (42.146, 4.73, (1.6968, 55.5)),
        (-1571.412, d25, None),  # 25
        (90.425, 0.1, (1.58946, 30.6)),
        (95.358, 4.58, (1.95906, 17.5)),
        (-70.903, 1.1, (1.9165, 31.6)),
        (27.596, d29, None),
        (38.213, 8.66, (1.497, 81.5)),  # 30
        (-65.399, 0.16, None),
        (-139.896, 1.45, (2.0509, 26.9)),
        (64.298, d33, None),
        (49.387, 3.26, (1.6968, 55.5)),
        (113.248, 21.8, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12730286B2/example-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
