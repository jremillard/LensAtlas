"""US8497931B2/example-2: miniature camera lens, 4 elements, 4.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.36 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.758, 0.69, (1.53368, 55.9)),
    (-7.326, 0.05, None),
    (9.4, 0.35, (1.61421, 25.6)),
    (2.029, 0.9, None),  # 5
    (-2.781, 0.45, (1.53368, 55.9)),
    (-0.977, 0.36, None),
    (-3.216, 0.38, (1.53368, 55.9)),
    (2.055, 0.82, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.1, None),
    (INF, 0.4, (1.5255, 62.5)),
    (INF, 0.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.201, -1.28866e-02, -3.4772e-03, -3.24761e-02, 3.19247e-02, 8.02252e-03, -3.41915e-02),
    3: (0.889, -2.11824e-02, 1.31154e-02, -2.90963e-02, 1.07345e-01, 6.71853e-03, -7.87256e-02),
    4: (-0.143, -2.91966e-02, -6.82619e-03, 6.70017e-02, 5.37757e-02, 1.08429e-01, -1.6383e-01),
    5: (-3.334, 3.59799e-02, 1.11407e-02, -6.04249e-02, 1.48819e-01, 3.4602e-02, -9.03667e-02),
    6: (-0.351, -7.45371e-02, 2.95904e-02, 1.64954e-02, -2.07768e-02, 3.10119e-03, 1.91666e-04),
    7: (-2.985, -1.20044e-01, 6.16549e-02, -8.76365e-03, 1.38155e-02, -5.04586e-04, -2.2558e-03),
    8: (-0.752, -8.58311e-04, -1.26174e-02, 8.14929e-03, -1.80902e-03, 2.8488e-04, -3.17689e-05),
    9: (-18.502, -7.38668e-02, 2.21581e-02, -7.80092e-03, 1.62771e-03, -1.87294e-04, 7.70351e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8497931B2/example-2")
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
