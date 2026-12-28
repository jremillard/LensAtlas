"""US7817352B2/embodiment-10: zoom lens, 8 elements, 6.34 to 18.08 mm, f/1.96 to 3.56. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d14, d20
    1: (6.34, 1.96, 14.0, 7.59, 0.505983),
    2: (10.72, 2.56, 5.92, 11.45, 0.507914),
    3: (18.08, 3.56, 1.15, 17.93, 0.529106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 9.57722e-04, -6.34113e-05, 2.14801e-06, -3.421e-08, 2.15103e-10),
    2: (0.0, 7.56659e-04, -6.70163e-05, 1.68608e-07, 7.76286e-08, -1.91822e-09),
    9: (0.0, -1.40806e-04, 3.06302e-06, -1.81087e-07, 3.31558e-09, 0.0),
    10: (0.0, 9.68134e-04, -3.49836e-06, -7.95269e-08, 5.61073e-09, 0.0),
    15: (0.0, -2.91282e-03, 3.46542e-04, -1.0658e-05, 0.0, 0.0),
    16: (0.0, -3.01357e-03, 2.99577e-04, -4.82336e-06, -1.55216e-07, 0.0),
}  # fmt: skip


def rows(d6, d14, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (18.462, 0.73, (1.80139, 45.45)),  # 1
        (5.886, 3.15, None),
        (10.18, 1.74, (1.80518, 25.46)),
        (33.752, 1.57, None),
        (-10.151, 0.6, (1.713, 53.93)),  # 5
        (-43.539, d6, None),
        (9.569, 1.96, (1.48749, 70.45)),  # 7: stop
        (-169.263, 0.1, None),
        (6.063, 2.3, (1.497, 81.61)),
        (251.755, 0.27, None),  # 10
        (9.793, 0.44, (2.1312, 24.07)),
        (5.562, 2.0, None),
        (-29.901, 1.19, (1.58144, 40.89)),
        (-9.099, d14, None),
        (-28.509, 0.77, (1.80139, 45.45)),  # 15
        (-100.0, 0.5, None),
        (INF, 0.64, (1.54892, 69.76)),
        (INF, 0.64, None),
        (INF, 0.64, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7817352B2/embodiment-10")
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
