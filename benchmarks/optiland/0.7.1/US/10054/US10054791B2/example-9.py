"""US10054791B2/example-9: wide-angle lens, 6 elements, 3.33 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.33 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.3736, 1.01, (1.58313, 59.38)),  # 1
    (3.3285, 2.445, None),
    (-14.597, 1.932, (1.8061, 40.93)),
    (-9.9257, 1.59, None),
    (INF, 0.25, None),  # 5: stop
    (9.4702, 0.8, (1.92286, 18.9)),
    (7.1652, 2.165, None),
    (8.8618, 2.385, (1.603, 65.44)),
    (-6.9866, 0.155, None),
    (7.0553, 3.556, (1.58913, 61.13)),  # 10
    (-5.4694, 0.529, None),
    (-4.2952, 0.8, (1.92286, 18.9)),
    (-25.5142, 3.2368, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0334431, -5.8024774e-05, 1.6955864e-06, 1.043149e-07, 2.5067838e-10, -3.8448124e-11, -2.2859516e-12),
    2: (-0.01969923, -2.8189727e-04, 2.1923972e-05, -2.7590165e-06, -1.053054e-06, -2.4352323e-08, 1.2838233e-08),
    3: (3.9803975, -2.4592151e-05, -1.4721083e-04, 3.345736e-05, -2.52162e-06, -4.7567233e-08, 2.0615387e-08),
    4: (-3.9122859, -1.354115e-04, 3.5104654e-05, 7.3374649e-06, -2.1893681e-06, 1.9800451e-07, 2.1789265e-08),
    8: (-3.3566731, 3.4500517e-04, -9.7141907e-05, -2.5227471e-06, -1.5434752e-06, 1.2915844e-08, -1.6042183e-08),
    9: (-1.066641328, -1.0417181e-04, -5.3439221e-05, 1.1083583e-07, -8.0806789e-07, 1.5164494e-09, -1.053533e-09),
    10: (-0.58945892, -4.2399135e-05, -4.4417478e-06, 7.917889e-07, 2.0223586e-08, 2.4212796e-08, -5.6950966e-09),
    11: (-0.03124535, 1.7945446e-05, 1.3280435e-05, 6.4981907e-07, -4.0474813e-08, 5.900376e-09, -5.4939693e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-9")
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
