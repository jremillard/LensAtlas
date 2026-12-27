"""US9116335B2/example-3: zoom lens, 11 elements, 5.17 to 82.14 mm, f/3.2 to 5.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d18, d21
    1: (5.17, 3.2, 0.43, 21.4, 6.76, 6.82),
    2: (27.9, 4.75, 19.06, 3.2, 5.55, 16.57),
    3: (82.14, 5.83, 29.02, 0.1, 23.99, 6.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.256117, -2.25456e-04, 1.0212e-05, -3.39102e-07, 1.24412e-08, -2.48564e-10),
    11: (-18.1471, 3.63649e-05, -9.77458e-06, 3.13539e-07, -6.9928e-09, -9.45264e-11),
    12: (0.53573, -1.09921e-03, -4.57317e-05, -1.37667e-06, 2.94977e-07, 1.41087e-08),
    13: (-10.665, 3.80632e-04, 2.45994e-04, 1.72528e-05, -1.26302e-06, 1.29932e-07),
    15: (4.49208, 1.87248e-03, 2.04984e-04, -1.59008e-05, -1.23179e-06, -7.04818e-08),
    16: (1.35013, 2.54657e-03, -1.68711e-04, -3.20779e-05, -4.08649e-06, -3.78599e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (47.548, 1.0, (1.85478, 24.8)),  # 1
        (31.684, 2.9, (1.497, 81.5)),
        (709.473, 0.2, None),
        (27.56, 2.0, (1.6968, 55.5)),
        (71.116, d5, None),  # 5
        (116.559, 0.65, (1.6968, 55.5)),
        (6.113, 3.9, None),
        (89.535, 0.5, (1.48749, 70.2)),
        (7.264, 0.2, None),
        (7.322, 2.0, (1.6355, 23.9)),  # 10
        (16.651, d11, None),
        (4.297, 1.5, (1.58313, 59.4)),
        (9.871, 0.58, None),
        (INF, 0.0, None),  # 14: stop
        (21.242, 0.7, (1.60737, 27)),  # 15
        (4.309, 0.6, None),
        (5.268, 1.4, (1.51823, 58.9)),
        (65.131, d18, None),
        (34.862, 1.85, (1.7725, 49.6)),
        (439.314, 0.5, (1.80518, 25.4)),  # 20
        (-64.421, d21, None),
        (INF, 1.0, (1.51633, 64.1)),
        (INF, 0.79, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9116335B2/example-3")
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
    # From surface 21, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[20:-1])
    )
print(json.dumps(out))
