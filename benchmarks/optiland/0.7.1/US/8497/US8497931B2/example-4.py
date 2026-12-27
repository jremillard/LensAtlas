"""US8497931B2/example-4: miniature camera lens, 4 elements, 3.96 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.15, None),  # 1: stop
    (1.643, 0.58, (1.53368, 55.9)),
    (-6.92, 0.05, None),
    (11.636, 0.35, (1.61421, 25.6)),
    (2.165, 0.83, None),  # 5
    (-2.312, 0.44, (1.53368, 55.9)),
    (-0.826, 0.14, None),
    (-4.818, 0.56, (1.53368, 55.9)),
    (1.351, 0.8, None),
    (INF, 0.3, (1.51633, 64.14)),  # 10
    (INF, 0.1, None),
    (INF, 0.4, (1.5255, 62.5)),
    (INF, 0.018, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.3, -1.41478e-02, -4.30498e-02, -6.2029e-02, 1.23895e-02, 1.30949e-03, 3.28896e-02),
    3: (30.668, -4.5229e-02, -6.12369e-02, -6.13748e-02, 8.19403e-02, 9.13529e-02, 4.10486e-01),
    4: (0.026, -3.2913e-02, -4.99091e-02, 5.93086e-02, 1.62547e-01, 2.5499e-01, -1.24494e-01),
    5: (-2.054, 4.80952e-02, -4.84885e-04, -3.7419e-02, 1.83169e-01, 9.61754e-02, -1.86825e-01),
    6: (0.67, -7.85923e-02, 2.23954e-02, -1.29784e-02, -2.49203e-03, 2.80051e-02, -5.81167e-02),
    7: (-3.25, -1.6221e-01, 7.82087e-02, -8.21294e-03, 7.86795e-03, -3.45497e-03, -2.30197e-03),
    8: (0.472, -8.23469e-03, -1.21244e-02, 8.70248e-03, -1.73017e-03, 2.66096e-04, -4.87987e-05),
    9: (-12.6, -7.45169e-02, 2.16041e-02, -7.44833e-03, 1.59104e-03, -2.30646e-04, 1.77307e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8497931B2/example-4")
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
