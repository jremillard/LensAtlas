"""US8982478B2/example-4: miniature camera lens, 5 elements, 4.24 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.24 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.169, None),  # 1: stop
    (1.6456, 0.728, (1.54488, 54.87)),
    (48.0664, 0.102, None),
    (76.001, 0.361, (1.63351, 23.63)),
    (3.4441, 0.311, None),  # 5
    (3.0909, 0.31, (1.53391, 55.89)),
    (4.1472, 0.494, None),
    (-3.0817, 0.382, (1.63351, 23.63)),
    (-4.414, 0.132, None),
    (1.1737, 0.499, (1.53391, 55.89)),  # 10
    (1.0455, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.594, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-22.1223, -3.0661e-02, 8.1788e-01, -8.29328e-01, 1.38771e+00, -1.58247e+01, 6.16707e+01, -1.1775e+02, 1.19149e+02, -5.35301e+01, 2.53106e+00, -1.26421e+01, 3.08315e+01, -1.9872e+01, 4.23219e+00),
    3: (976.09, -1.25823e-02, -1.06353e-02, 3.38443e-01, -1.93971e+00, 4.09575e+00, -3.48099e+00, 1.36495e+00, -5.35952e+00, 1.10811e+01, -6.52155e+00, -2.15542e+00, 2.82575e+00, 3.10206e-01, -6.12873e-01),
    4: (-1052.14, 6.46335e-03, -4.68301e-02, -1.15373e-01, 1.85811e+00, -7.5101e+00, 1.43611e+01, -1.05106e+01, -3.03285e+00, -6.11516e-01, 2.31587e+01, -2.77712e+01, 9.72692e+00, 1.92615e+00, -1.43674e+00),
    5: (-0.247953, 3.44177e-02, -2.25718e-01, 6.02536e-01, -8.59549e-01, 5.59374e-01, 5.33842e-01, -1.03101e+00, 7.42976e-01, -1.87231e+00, 3.0459e+00, -1.6346e+00, -2.71954e-01, 6.82638e-01, -2.63106e-01),
    6: (-80.9236, -8.066e-02, 9.08445e-01, -2.66617e+00, 3.74952e+00, -3.25196e+00, 1.54687e+00, -1.48377e+00, 4.98099e+00, -5.92089e+00, -8.40973e-02, 4.81139e+00, -3.49611e+00, 1.12521e+00, -2.07764e-01),
    7: (-40.391, 2.46493e-02, -1.31637e-01, 6.38427e-01, -1.99122e+00, 1.08536e+00, 6.80206e-01, 6.05992e-01, -2.48509e+00, 9.99988e-01, 7.49761e-01, -4.23847e-01, 7.37991e-02, -1.95774e-01, 1.05976e-01),
    8: (-86.6124, -1.64655e-01, 7.262e-01, -1.07381e+00, 1.18674e+00, -6.93271e-01, -8.99337e-01, 8.9586e-01, 1.01133e+00, -1.16606e+00, -3.36234e-01, 6.92828e-01, -1.6687e-01, -4.64057e-02, 1.83182e-02),
    9: (-20.8212, -2.88237e-02, -4.5802e-01, 1.66869e+00, 2.19994e-01, -7.70023e+00, 1.44667e+01, -1.40306e+01, 9.87605e+00, -8.98557e+00, 1.06707e+01, -9.53724e+00, 5.18913e+00, -1.53799e+00, 1.90728e-01),
    10: (-35.5114, 5.9129e-01, -7.85842e-01, -1.53942e-01, 8.77829e-01, -5.54386e-01, -1.9358e-01, 3.50534e-01, -1.14058e-01, 1.96864e-02, -2.05453e-02, 6.18016e-03, 2.35002e-03, -1.17051e-03, 1.08462e-04),
    11: (-3.6095, 2.48946e-01, -1.39312e+00, 3.47528e+00, -5.43178e+00, 5.00594e+00, -2.42302e+00, 3.07306e-01, 1.43174e-01, 3.79532e-02, -1.39558e-01, 5.22152e-02, -4.8354e-03, -1.24948e-03, 2.34427e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982478B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
