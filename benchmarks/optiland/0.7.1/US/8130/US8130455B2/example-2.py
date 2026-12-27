"""US8130455B2/example-2: miniature camera lens, 4 elements, 5.64 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.64 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (2.175, 0.97, (1.5318, 56)),
    (122.649, 0.12, None),
    (6.34, 0.4, (1.583, 30)),
    (2.157, 1.21, None),  # 5
    (-26.733, 1.39, (1.5318, 56)),
    (-1.546, 0.48, None),
    (-9.606, 0.5, (1.5318, 56)),
    (1.896, 0.6, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.931334, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.43699, -3.5815e-04, 1.6135e-03, 1.5027e-03, 1.5586e-04, 0.0, 0.0),
    3: (30.0, 1.1786e-02, 1.7135e-02, 9.4718e-03, -2.6634e-03, 0.0, 0.0),
    4: (7.4875, -4.4145e-02, 2.9419e-02, -4.925e-03, 6.4643e-03, -4.4251e-03, 0.0),
    5: (-2.6561, -5.9955e-03, 1.737e-02, -6.0136e-03, 4.4566e-03, -1.7748e-03, 0.0),
    6: (-30.0, -6.7686e-03, 1.7809e-03, -1.6667e-04, 5.5864e-05, -2.1948e-05, 0.0),
    7: (-4.3289, -3.2933e-02, 1.0621e-02, -1.6646e-03, 3.1212e-04, -3.7925e-05, 0.0),
    8: (4.5872, -2.3064e-02, 7.5487e-03, -3.838e-04, -8.2178e-05, 1.2549e-05, -5.334e-07),
    9: (-9.1691, -2.2993e-02, 4.6131e-03, -6.3951e-04, 5.9737e-05, -2.7859e-06, 3.6304e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8130455B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
