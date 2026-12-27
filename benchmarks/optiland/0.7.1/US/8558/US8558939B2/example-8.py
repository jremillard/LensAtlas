"""US8558939B2/example-8: miniature camera lens, 3 elements, 3.68 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),  # 2: stop
    (1.06, 0.8, (1.5691, 71.3)),
    (1.809, 0.53, None),
    (-150.54, 0.3, (1.8136, 25.7)),  # 5
    (9.457, 0.43, None),
    (3.094, 0.7, (1.5831, 59.4)),
    (2.246, 0.19, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.1, None),  # 10
    (INF, 0.5, (1.4714, 65.2)),
    (INF, 0.19, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.21132, 2.5157e-02, 5.7169e-02, -5.3583e-02, 1.7446e-01, -4.9898e-02, -6.4533e-02, 0.0),
    4: (5.3495, 4.1313e-02, -1.5012e-01, 5.8596e-01, 6.9349e-02, -3.2662e+00, 6.2554e+00, 0.0),
    5: (0.54383, -1.5035e-01, 8.7564e-02, -3.0077e-01, 6.3234e-02, -8.4388e-01, 2.2945e+00, -1.9267e+00),
    6: (-44.723, -1.1815e-01, 9.7851e-02, -6.4397e-02, -3.4183e-02, -5.6317e-04, 9.1134e-02, -5.3866e-02),
    7: (-11.656, -1.6913e-01, 4.1204e-02, 1.6015e-03, 2.3538e-03, -3.4018e-04, -5.5183e-04, 9.6269e-05),
    8: (-6.3476, -1.1136e-01, 2.3821e-02, -1.1363e-02, 2.2894e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-8")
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
