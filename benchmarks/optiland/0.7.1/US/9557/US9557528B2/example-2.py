"""US9557528B2/example-2: miniature camera lens, 5 elements, 3.77 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 3.77 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1
    (2.246, 0.79, (1.5447, 56.2)),
    (-12.11, 0.01, None),
    (INF, 0.09, None),  # 4: stop
    (34.556, 0.3, (1.632, 23.4)),  # 5
    (3.139, 0.25, None),
    (6.535, 0.54, (1.5447, 56.2)),
    (-12.582, 0.57, None),
    (-3.876, 0.49, (1.5447, 56.2)),
    (-1.471, 0.17, None),  # 10
    (9.065, 0.51, (1.5447, 56.2)),
    (1.755, 0.37, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.77, None),
]

ASPHERES = {  # surface: K, A2, A4, ... A14
    1: (0.0, -2.81e+00, 2.4e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.45246, 0.0, -1.0932e-02, 3.6384e-03, -1.8871e-02, 1.2051e-02, -4.4115e-03, 1.0313e-04),
    3: (49.619, 0.0, -3.63e-02, 1.0895e-01, -1.9197e-01, 1.9397e-01, -1.155e-01, 2.8105e-02),
    5: (4.0042, 0.0, -4.9226e-02, 1.8739e-01, -2.187e-01, 1.3043e-01, -3.359e-02, -1.8412e-04),
    6: (-9.5512, 0.0, -9.3803e-03, 1.106e-01, -8.1446e-02, 2.2637e-02, -6.5756e-03, 5.9251e-03),
    7: (24.268, 0.0, -6.4209e-02, -9.1824e-03, 4.8691e-02, -6.9118e-02, 5.2774e-02, -1.6442e-02),
    8: (-25.925, 0.0, -3.7441e-02, 2.7196e-03, -1.9187e-02, 8.9742e-03, 2.3239e-03, -6.8528e-04),
    9: (3.3241, 0.0, 1.5964e-02, 8.4941e-03, -6.4774e-03, -1.4912e-03, 1.7909e-03, -2.4621e-04),
    10: (-4.9008, 0.0, -4.3541e-02, 3.2728e-02, -3.0077e-03, -9.9776e-05, -3.7246e-04, 8.1688e-05),
    11: (3.9174, 0.0, -9.3039e-02, 2.365e-02, -4.5756e-04, -5.7828e-04, 8.0939e-05, -3.2607e-06),
    12: (-9.2347, 0.0, -5.4027e-02, 1.3428e-02, -2.5193e-03, 2.676e-04, -9.9631e-06, -6.7193e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557528B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [*terms],  # starts with r^2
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
