"""US8964304B2/example-3: zoom lens, 7 elements, 5.5 to 55.5 mm, f/3.55 to 5.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d4, d8, d13, d15
    1: (5.5, 3.55, 0.86, 17.55, 4.14, 6.91),
    2: (8.3, 4.0, 3.03, 11.23, 4.41, 8.61),
    3: (25.74, 5.01, 16.83, 3.2, 6.56, 11.65),
    4: (55.5, 5.77, 24.72, 0.2, 16.23, 5.3),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    5: (0.0, 0.0, 0.0, 0.0, 3.43665e-07, 0.0, -6.54976e-08, 0.0, 1.23544e-09, 0.0, 0.0),
    6: (-0.659011, -1.9629e-04, 3.54302e-04, -1.40048e-04, 4.63082e-05, -6.26649e-06, 4.99993e-07, 0.0, -2.85268e-08, 0.0, 6.48616e-10),
    9: (-0.469289, 0.0, 4.80005e-04, 0.0, 2.84921e-05, 0.0, 4.53903e-06, 0.0, 3.26745e-06, 0.0, 0.0),
    10: (0.0, 0.0, 6.42311e-04, 0.0, -4.24644e-05, 0.0, 2.98591e-05, 0.0, 0.0, 0.0, 0.0),
    14: (11.4452, -2.36926e-04, -1.55084e-05, 0.0, 8.79116e-06, 0.0, -6.71301e-07, 0.0, 1.50625e-08, 0.0, 0.0),
    15: (0.0, 0.0, 8.64915e-05, 0.0, 1.85921e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13, d15):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (25.101, 0.3, (2.04632, 24.6)),  # 1
        (17.257, 0.08, None),
        (17.677, 1.85, (1.82103, 51.1)),
        (218.206, d4, None),
        (-45.88, 0.25, (2.04923, 39.2)),  # 5
        (5.373, 0.58, None),
        (7.324, 1.29, (2.18622, 20.7)),
        (17.667, d8, None),
        (3.616, 0.87, (1.74782, 62.9)),
        (22.735, 0.15, None),  # 10
        (4.382, 0.35, (2.00069, 25.5)),
        (2.762, 0.8, None),
        (INF, d13, None),  # 13: stop
        (22.197, 0.75, (1.75501, 51.2)),
        (-78.832, d15, None),  # 15
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8964304B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
print(json.dumps(out))
