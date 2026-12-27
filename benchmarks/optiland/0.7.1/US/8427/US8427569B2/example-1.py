"""US8427569B2/example-1: miniature camera lens, 5 elements, 5.35 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.35 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.868, 0.99, (1.5447, 56.2)),  # 1
    (-12.867, 0.03, None),
    (INF, 0.07, None),  # 3: stop
    (-77.808, 0.3, (1.632, 23.4)),
    (3.13, 0.52, None),  # 5
    (-7.802, 0.49, (1.632, 23.4)),
    (-5.364, 0.45, None),
    (-3.734, 0.89, (1.5447, 56.2)),
    (-1.726, 0.67, None),
    (-3.739, 0.5, (1.5447, 56.2)),  # 10
    (3.354, 0.6, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.350956, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.086114, -3.6919e-03, -1.143e-03, -2.9234e-03, 6.6419e-04, 3.5265e-04, -7.1249e-04),
    2: (-30.0, 4.4743e-03, 5.9395e-03, -2.09e-03, -8.7392e-03, -4.9763e-03, 6.9078e-03),
    4: (-30.0, 8.271e-03, 4.1884e-02, -2.6557e-02, -6.8997e-03, 9.5617e-03, 7.3542e-05),
    5: (-2.3003, 2.2682e-02, 5.437e-02, -3.2869e-02, 2.4226e-02, -1.222e-03, 2.9419e-04),
    6: (8.2463, -4.3229e-02, -4.0332e-03, 1.5689e-02, -3.7481e-03, -8.8751e-03, 7.6279e-03),
    7: (2.9935, -2.2578e-02, 3.041e-03, 2.1938e-03, -2.6762e-04, -1.4594e-04, 1.059e-04),
    8: (0.30708, -8.5437e-03, 2.6674e-03, -6.8745e-04, 4.3849e-05, 8.9749e-05, 2.8962e-07),
    9: (-3.572, -3.5914e-02, 1.033e-02, -2.0492e-03, 3.6205e-04, -3.2677e-06, -7.4676e-07),
    10: (-2.0269, -3.5375e-02, 9.3988e-03, -4.0696e-04, -1.4538e-04, 2.6796e-05, -1.4283e-06),
    11: (-21.437, -2.9215e-02, 4.9291e-03, -6.8365e-04, 6.2355e-05, -4.4044e-06, 1.8806e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427569B2/example-1")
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
