"""US9952406B2/table-9: miniature camera lens, 7 elements, 4.4 mm, f/2.256. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.4 / 2.256

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.931, 0.367, (1.544, 56.1)),  # 1: stop
    (2.993, 0.103, None),
    (2.75, 0.411, (1.544, 56.1)),
    (-11.262, 0.1, None),
    (-13.547, 0.24, (1.639, 23.2)),  # 5
    (4.743, 0.219, None),
    (3.212, 0.285, (1.544, 56.1)),
    (4.233, 0.33, None),
    (-6.818, 0.371, (1.544, 56.1)),
    (-2.855, 0.138, None),  # 10
    (-2.675, 0.428, (1.639, 23.2)),
    (-2.329, 0.323, None),
    (14.684, 0.674, (1.534, 55.7)),
    (1.55, 0.213, None),
    (INF, 0.3, (1.517, 64.2)),  # 15
    (INF, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.318, -2.7e-02, -3.3e-02, 5e-03, -3.4e-02, 1.8e-02),
    2: (0.0, -9.4e-02, -5.2e-02, 1.66e-01, -1.86e-01, 6.4e-02),
    3: (0.0, -3.4e-02, -2e-02, 2.02e-01, -1.53e-01, 3e-02),
    4: (-24.417, -1.7e-02, -1.06e-01, 2.54e-01, -1.79e-01, 3.8e-02),
    5: (-38.652, 2.3e-02, -1.15e-01, 2.11e-01, -1.75e-01, 6.5e-02),
    6: (18.097, -1.2e-02, 3.5e-02, -3e-02, 1.2e-02, 1e-02),
    7: (0.0, -1.57e-01, 1.28e-01, -1e-01, 6.8e-02, -2.4e-02),
    8: (-3.129, -1.41e-01, 9.9e-02, -8.2e-02, 6.5e-02, -1.9e-02),
    9: (13.482, -1.22e-01, 1.01e-01, -6.8e-02, 2.9e-02, -3e-03),
    11: (0.0, 2.36e-01, -2.55e-01, 1.39e-01, -4.9e-02, 7e-03),
    12: (0.598, 2.2e-01, -1.97e-01, 9.6e-02, -2.8e-02, 3e-03),
    13: (-62.71, -1.32e-01, 8e-03, 3e-03, -1e-03, 0.0),
    14: (-7.444, -5.9e-02, 1.5e-02, -3e-03, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9952406B2/table-9")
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
# From surface 14, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[13:-1])
print(json.dumps(out))
