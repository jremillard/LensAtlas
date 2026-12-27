"""US8558939B2/example-7: miniature camera lens, 3 elements, 3.39 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.39 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),  # 2: stop
    (1.031, 0.71, (1.5691, 71.3)),
    (1.981, 0.39, None),
    (-2.569, 0.55, (1.8136, 25.7)),  # 5
    (-2.808, 0.65, None),
    (3.252, 0.56, (1.5831, 59.4)),
    (1.795, 0.2, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.1, None),  # 10
    (INF, 0.5, (1.4714, 65.2)),
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.13449, 3.9886e-02, 6.6366e-02, -1.8976e-02, 1.9128e-01, -2.9826e-02, 7.624e-02, 0.0),
    4: (7.4687, 2.7397e-02, 7.8392e-03, 1.9742e-01, -2.8319e-01, -4.919e-01, 5.9938e+00, 0.0),
    5: (-26.102, -3.3539e-01, 2.7367e-01, -2.7429e-01, -3.3272e-01, -1.0195e+00, 3.5232e+00, -2.7483e+00),
    6: (2.3386, -7.469e-02, 1.1859e-01, -4.7898e-02, -1.9613e-02, 1.6142e-02, 9.6339e-02, -7.4998e-02),
    7: (-50.0, -1.6272e-01, 3.7221e-02, -2.6682e-03, 1.786e-03, 2.6062e-04, -1.8932e-04, -7.9133e-06),
    8: (-11.1, -9.3971e-02, 2.3628e-02, -1.1736e-02, 2.2421e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-7")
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
