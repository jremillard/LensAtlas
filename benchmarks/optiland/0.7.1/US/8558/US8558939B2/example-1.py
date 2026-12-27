"""US8558939B2/example-1: miniature camera lens, 3 elements, 3.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),  # 2: stop
    (1.054, 0.72, (1.5802, 56.3)),
    (2.027, 0.39, None),
    (-3.116, 0.55, (1.8047, 24.3)),  # 5
    (-4.835, 0.63, None),
    (3.618, 0.7, (1.5802, 56.3)),
    (2.161, 0.19, None),
    (INF, 0.15, (1.5139, 60.7)),
    (INF, 0.18, None),  # 10
    (INF, 0.5, (1.4692, 61.7)),
    (INF, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.14294, 3.8162e-02, 6.317e-02, -2.0792e-02, 1.8432e-01, -4.827e-02, 9.4529e-02, 0.0),
    4: (8.0226, 7.4974e-03, 6.4686e-02, 1.9354e-01, -5.0703e-01, -3.4529e-01, 5.9938e+00, 0.0),
    5: (-49.984, -3.1608e-01, 3.4755e-01, -1.7102e-01, -4.1506e-01, -1.342e+00, 5.0594e+00, -2.7483e+00),
    6: (1.6674, -7.9727e-02, 1.3899e-01, -4.4057e-02, -1.9369e-02, 1.6993e-02, 9.3716e-02, -8.0329e-02),
    7: (-44.874, -1.4756e-01, 3.5194e-02, -3.2262e-03, 1.8592e-03, 3.6658e-04, -1.6039e-04, -3.1846e-05),
    8: (-10.719, -9.6568e-02, 2.6771e-02, -1.1261e-02, 1.9879e-03, 1.5579e-04, -1.2433e-04, 1.5264e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-1")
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
