"""US9423594B2/example-5: miniature camera lens, 6 elements, 2.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.9096, 0.4, (1.53385, 53.84)),  # 1
    (-2.5401, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (2.3521, 0.97, (1.53385, 53.84)),
    (-1.0668, 0.07, None),  # 5
    (-1.5305, 0.3, (1.63351, 23.63)),
    (-7.8489, 0.68, None),
    (-0.6546, 0.46, (1.53385, 53.84)),
    (-0.8231, 0.1, None),
    (4.0677, 0.43, (1.53385, 53.84)),  # 10
    (4.4364, 0.09, None),
    (1.3038, 0.49, (1.53385, 53.84)),
    (1.1087, 0.4, None),
    (INF, 0.15, (1.51633, 64.14)),
    (INF, 0.45, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-1.72414065, 5.3029831e-03, 3.0171092e-03, -5.015994e-03, -6.7785265e-03, 3.657367e-03, 6.6336341e-03, 4.0106227e-02, -3.1511012e-02),
    2: (-2.0000009, 1.2807595e-03, 1.7548288e-03, 5.4307186e-03, -7.9727244e-03, -7.2095863e-02, 7.8837308e-02, 2.9707573e-01, -2.6618004e-01),
    4: (-21.911192, -4.0542422e-03, 2.7059062e-01, -5.1472592e-01, 4.3287143e-01, -1.1448181e-01, -4.8200555e-01, 6.0505371e-01, -2.0564397e-01),
    5: (-0.13615808, 1.5255859e-01, -1.6995392e-02, 1.2025847e-01, -2.2793456e-01, -1.0085391e-01, 6.6260916e-02, -1.0443011e-01, 2.6036557e-01),
    6: (-6.0690808, 1.6588178e-01, -1.8333646e-01, 8.971497e-02, -3.2396606e-01, -1.4163554e-01, 2.6157833e-01, -2.4276704e-02, 1.0486104e-01),
    7: (-10.9886759, 7.5695223e-02, -8.3896701e-02, 4.2748989e-01, -9.9590634e-01, 8.6468551e-01, -2.4727759e-01, -2.8671584e-02, 5.8489717e-03),
    8: (-1.56872471, -2.6274957e-01, 1.1145062e+00, -3.1323307e+00, 5.0960372e+00, -4.2060176e+00, 1.2419926e+00, 4.580442e-01, -2.8899158e-01),
    9: (-1.23990487, -1.8656113e-01, 7.9375996e-01, -1.7674045e+00, 1.9875314e+00, -9.7823717e-01, -6.9593943e-02, 2.7053658e-01, -6.32474e-02),
    10: (-0.26505941, 1.062223e-01, -7.8923386e-02, -1.7234094e-02, -1.0128434e-03, 7.6320836e-04, 7.2753813e-04, 1.2236531e-04, -8.5197587e-04),
    11: (-0.16901763, 1.9967192e-02, -2.6783706e-02, -6.0221716e-03, -2.6656139e-03, -1.004147e-03, -3.3642088e-04, 5.2870729e-05, 2.4470647e-04),
    12: (-1.92745322, 2.0586163e-02, -5.2595791e-01, 4.7324917e-01, -1.3942886e-01, -4.0941457e-02, 4.2426512e-02, -1.1319902e-02, 1.033898e-03),
    13: (-7.8535211, 1.0782151e-01, -2.4425677e-01, 1.2055679e-01, 3.0130206e-02, -6.0162165e-02, 2.7425259e-02, -5.5880227e-03, 4.2772065e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423594B2/example-5")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
