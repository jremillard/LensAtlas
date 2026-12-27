"""US9678306B2/example-3: miniature camera lens, 5 elements, 3.03 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.03 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.155, None),  # 1: stop
    (1.38, 0.411, (1.544, 55.57)),
    (26.639, 0.069, None),
    (8.467, 0.19, (1.635, 23.97)),
    (1.828, 0.168, None),  # 5
    (1.69, 0.242, (1.535, 56.16)),
    (2.681, 0.475, None),
    (-1.826, 0.403, (1.544, 55.57)),
    (-0.666, 0.065, None),
    (4.555, 0.369, (1.535, 56.16)),  # 10
    (0.725, 0.184, None),
    (INF, 0.195, (1.535, 56.16)),
    (INF, 0.15, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.6, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.444, -5.443e-02, 6.972e-02, -6.672e-01, 7.618e-01, 9.297e-01, -2.958e+00),
    3: (0.0, -3.053e-01, 1.952e+00, -8.107e+00, 1.821e+01, -2.561e+01, 1.557e+01),
    4: (0.0, -5.446e-01, 3.609e+00, -1.232e+01, 2.458e+01, -3.265e+01, 2.091e+01),
    5: (-21.78, -1.257e-01, 1.565e+00, -4.105e+00, 5.931e+00, -6.942e+00, 4.411e+00),
    6: (0.0, -4.726e-01, 4.54e-01, -5.755e-01, 1.126e+00, -8.412e-01, 0.0),
    7: (0.0, -1.805e-01, -2.462e-02, -2.497e-01, 5.553e-01, 0.0, 0.0),
    8: (0.0, 1.29e-01, 3.617e-02, -1.011e-01, -1.672e-01, 1.217e-01, 0.0),
    9: (-3.94, -2.073e-01, 3.303e-01, -1.691e-01, 9.536e-02, -6.336e-02, 1.149e-02),
    10: (0.0, -2.812e-01, 7.04e-02, 2.322e-02, -1.402e-02, 3.049e-03, -4.438e-04),
    11: (-6.903, -2.091e-01, 1.05e-01, -5.249e-02, 1.567e-02, -2.204e-03, 8.336e-05),
    12: (0.0, -1.928e-03, 1.22e-03, 1.584e-04, -1.395e-04, 0.0, 0.0),
    13: (0.0, 1.79e-02, -3.763e-03, -1.215e-04, -4.048e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678306B2/example-3")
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
# From surface 11, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[10:-1])
print(json.dumps(out))
