"""US10054791B2/example-8: wide-angle lens, 6 elements, 3.327 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 3.327 / 2.28

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.3736, 1.01, (1.58313, 59.38)),  # 1
    (3.3334, 2.457, None),
    (-14.4586, 1.961, (1.8061, 40.93)),
    (-9.7697, 1.59, None),
    (INF, 0.25, None),  # 5: stop
    (9.381, 0.8, (1.92286, 18.9)),
    (7.0625, 2.158, None),
    (9.0419, 2.369, (1.61881, 63.85)),
    (-7.0401, 0.155, None),
    (7.1408, 3.526, (1.58913, 61.13)),  # 10
    (-5.4447, 0.515, None),
    (-4.2995, 0.818, (1.92286, 18.9)),
    (-26.603, 3.2364, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0334726, -5.8024852e-05, 1.6956276e-06, 1.0430474e-07, 2.4946414e-10, -3.8427086e-11, -2.2861582e-12),
    2: (-0.01969876, -2.8189771e-04, 2.1923822e-05, -2.7579193e-06, -1.0524835e-06, -2.4352323e-08, 1.2203478e-08),
    3: (3.9801959, -2.4590119e-05, -1.472108e-04, 3.3457329e-05, -2.5235853e-06, -4.8215408e-08, 1.9791472e-08),
    4: (-3.9122855, -1.3544314e-04, 3.510472e-05, 7.338716e-06, -2.1960366e-06, 1.9110873e-07, 2.1131665e-08),
    8: (-3.3562538, 3.4502806e-04, -9.7141826e-05, -2.5159409e-06, -1.5338407e-06, 1.011612e-08, -1.5851986e-08),
    9: (-1.066647527, -1.0417222e-04, -5.3439129e-05, 1.1094541e-07, -8.0812181e-07, 1.3572568e-09, -1.064937e-09),
    10: (-0.58947117, -4.2400364e-05, -4.4416486e-06, 7.9193048e-07, 2.0221549e-08, 2.4127158e-08, -5.7014824e-09),
    11: (-0.03124255, 1.7945755e-05, 1.328057e-05, 6.4989595e-07, -4.038978e-08, 5.84066e-09, -5.4950473e-09),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10054791B2/example-8")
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
