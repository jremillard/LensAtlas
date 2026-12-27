"""US9671587B2/example-7: miniature camera lens, 4 elements, 3.04 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.04 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.147, None),  # 1: stop
    (1.376, 0.642, (1.544, 55.57)),
    (-6.877, 0.015, None),
    (20.78, 0.19, (1.635, 23.91)),
    (2.356, 0.545, None),  # 5
    (-2.016, 0.766, (1.544, 55.57)),
    (-0.61, 0.064, None),
    (2.923, 0.27, (1.535, 56.16)),
    (0.561, 0.238, None),
    (INF, 0.2, (1.535, 56.16)),  # 10
    (INF, 0.21, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0454, -5.104e-02, 1.173e-01, -3.819e-01, 9.045e-03, 7.462e-01, -1.145e+00, 4.398e-11),
    3: (19.43, -2.582e-01, 9.504e-01, -3.813e+00, 6.848e+00, -6.288e+00, 2.367e+00, 2.078e-05),
    4: (0.0, -1.939e-01, 1.031e+00, -4.297e+00, 8.155e+00, -7.332e+00, 2.903e+00, 0.0),
    5: (5.091, 4.344e-02, 9.404e-02, -7.332e-01, 1.596e+00, -1.432e+00, 6.301e-01, 0.0),
    6: (0.571, 2.973e-02, -2.615e-01, 3.604e-01, -1.984e-01, -1.182e-05, 0.0, 0.0),
    7: (-4.387, -2.214e-01, 1.126e-01, -9.494e-02, 5.552e-02, 5.303e-02, -3.201e-02, 0.0),
    8: (0.0, -2.93e-01, 7.071e-02, 1.607e-02, -9.169e-03, 1.059e-03, 0.0, 0.0),
    9: (-5.466, -1.806e-01, 8.694e-02, -4.18e-02, 1.181e-02, -1.612e-03, 6.331e-05, 0.0),
    10: (0.0, 2.284e-02, -4.013e-03, -3.028e-04, 8.434e-06, 0.0, 0.0, 0.0),
    11: (0.0, 2.862e-02, -3.626e-03, -5.976e-04, 2.217e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9671587B2/example-7")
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
# From surface 9, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[8:-1])
print(json.dumps(out))
