"""US7474478B2/example-1: miniature camera lens, 4 elements, 4.83 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.547, 1.0, (1.5318, 56)),  # 1: stop
    (-5.329, 0.1, None),
    (8.764, 0.58, (1.583, 30)),
    (1.829, 0.7, None),
    (-14.166, 1.18, (1.5318, 56)),  # 5
    (-1.526, 0.12, None),
    (4.713, 0.75, (1.5318, 56)),
    (1.27, 0.6, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 0.816702, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.24608, -7.24747e-03, 2.86131e-03, -8.01964e-03, 4.22259e-03, 0.0),
    2: (-13.8805, 9.33357e-03, 2.41644e-03, 2.41086e-03, -4.19755e-03, 0.0),
    3: (26.6729, -3.03043e-02, 6.88966e-03, 1.66187e-02, -1.03492e-02, 0.0),
    4: (-1.43967, -2.70965e-02, 1.24262e-02, 3.82507e-03, -1.71026e-04, -8.24292e-04),
    5: (-12.9781, 4.66367e-02, -2.51881e-02, 8.11055e-03, -1.12528e-03, 9.06829e-05),
    6: (-5.4905, -2.43556e-02, 1.2271e-02, -3.14517e-03, 1.28855e-03, -1.79633e-04),
    7: (0.127233, -8.84671e-02, 1.81571e-02, -7.71506e-04, -1.02829e-04, 7.06265e-06),
    8: (-6.0395, -5.35156e-02, 1.1543e-02, -1.99213e-03, 2.06251e-04, -8.8123e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7474478B2/example-1")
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
