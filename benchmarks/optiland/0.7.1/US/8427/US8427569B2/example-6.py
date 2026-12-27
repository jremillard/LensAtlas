"""US8427569B2/example-6: miniature camera lens, 5 elements, 5.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.729, 0.86, (1.5447, 56.2)),  # 1
    (-20.8, 0.03, None),
    (INF, 0.07, None),  # 3: stop
    (-21.488, 0.3, (1.632, 23.4)),
    (3.677, 0.47, None),  # 5
    (-7.887, 0.49, (1.632, 23.4)),
    (-6.594, 0.59, None),
    (-4.09, 0.76, (1.5447, 56.2)),
    (-1.46, 0.5, None),
    (-2.47, 0.45, (1.5447, 56.2)),  # 10
    (3.551, 0.6, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.437284, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.063943, -3.3617e-03, -6.0573e-04, -7.0508e-03, 2.0424e-03, 2.2804e-03, -3.1162e-03),
    2: (-30.0, -6.0841e-03, 1.0661e-02, 1.1803e-03, -1.3577e-02, -1.2161e-02, 1.1602e-02),
    4: (-30.0, 1.279e-02, 5.3609e-02, -3.095e-02, -1.0729e-02, 2.3044e-02, -1.5764e-02),
    5: (-0.98249, 3.1494e-02, 6.9027e-02, -3.6243e-02, 1.6717e-02, 3.8281e-02, -2.5688e-02),
    6: (21.294, -6.3074e-02, -1.0415e-02, 2.8631e-02, -2.0777e-03, -1.2482e-02, 1.3343e-02),
    7: (12.399, -4.4413e-02, 1.7926e-04, 2.4801e-03, 1.6956e-03, 1.0545e-03, -3.0496e-04),
    8: (1.1912, -1.737e-02, -1.2267e-03, -1.3597e-03, -2.7798e-04, -1.5744e-05, 5.0323e-05),
    9: (-3.5985, -2.8074e-02, 1.3549e-02, -2.6273e-03, 1.6011e-04, -1.5354e-05, 4.0283e-06),
    10: (-10.262, -3.3268e-02, 9.5151e-03, -4.237e-04, -1.5647e-04, 2.5235e-05, -1.1601e-06),
    11: (-26.98, -2.7359e-02, 4.433e-03, -6.867e-04, 6.7313e-05, -4.0187e-06, 1.3746e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8427569B2/example-6")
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
