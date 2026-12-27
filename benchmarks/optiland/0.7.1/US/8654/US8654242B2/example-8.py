"""US8654242B2/example-8: miniature camera lens, 4 elements, 3.83 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.83 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (3.182, 0.668, (1.5447, 56.15)),
    (-2.913, 0.05, None),
    (3.967, 0.3, (1.632, 23.41)),
    (1.575, 0.879, None),  # 5
    (-9.756, 1.02, (1.5447, 56.15)),
    (-1.928, 0.435, None),
    (1.186, 0.4, (1.5447, 56.15)),
    (0.75, 0.8, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.298, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-4.5758, -2.8424e-02, -3.9239e-02, -1.2479e-02, 1.4456e-02, -2.1717e-02),
    3: (-0.74241, -2.7292e-02, -7.6425e-03, -1.8638e-02, 1.0818e-02, -9.7311e-03),
    4: (-14.695, -5.9815e-02, 7.3392e-02, -2.6102e-03, -1.3526e-02, 4.2023e-03),
    5: (-5.2113, 2.6371e-02, 4.6057e-03, 1.1422e-02, -3.2746e-03, -5.12e-04),
    6: (30.0, 3.0411e-02, -3.886e-02, 1.5273e-02, -2.4488e-03, -5.4631e-04),
    7: (-0.99516, 1.4879e-03, 1.148e-02, -1.5562e-02, 6.2762e-03, -9.6329e-04),
    8: (-4.4069, -1.3395e-01, 3.2661e-02, -5.1361e-03, 7.1764e-04, -5.5404e-05),
    9: (-2.7724, -9.4378e-02, 2.9651e-02, -6.0688e-03, 6.8145e-04, -3.1543e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-8")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
print(json.dumps(out))
