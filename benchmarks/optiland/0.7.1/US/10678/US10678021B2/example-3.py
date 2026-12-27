"""US10678021B2/example-3: miniature camera lens, 6 elements, 5.56 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.56 / 1.85
HALF_FIELD = 38.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.7, None),  # 1: stop
    (1.8455, 0.8971, (1.544, 55.86)),
    (10.8183, 0.0768, None),
    (13.4155, 0.272, (1.661, 20.37)),
    (4.1391, 0.5373, None),  # 5
    (37.3848, 0.3132, (1.661, 20.37)),
    (27.8952, 0.1923, None),
    (-6.2573, 0.6606, (1.535, 55.66)),
    (-3.6041, 0.6714, None),
    (10.2553, 0.56, (1.661, 20.37)),  # 10
    (359.8995, 0.236, None),
    (38.8894, 0.5029, (1.535, 55.66)),
    (2.321, 0.7677, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2838, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -4.946121e-04, 5.786111e-03, -4.149531e-03, 1.929501e-03, -2.96148e-04, 6.614429e-05, -2.468631e-05, 0.0, 0.0),
    3: (0.0, 2.26708e-02, -8.749157e-02, 1.610588e-01, -1.573373e-01, 8.642653e-02, -2.498795e-02, 2.952803e-03, 0.0, 0.0),
    4: (0.0, 2.353818e-02, -5.306485e-02, 1.040789e-01, -9.874235e-02, 5.254263e-02, -1.424717e-02, 1.563187e-03, 0.0, 0.0),
    5: (0.0, 3.022076e-02, -4.4061e-03, 2.695961e-02, -4.023377e-02, 6.427705e-02, -5.243613e-02, 1.777252e-02, 0.0, 0.0),
    6: (0.0, -4.770152e-02, -7.447459e-02, 8.800908e-02, -4.356354e-02, -3.543918e-02, 4.708012e-02, -1.320184e-02, 0.0, 0.0),
    7: (0.0, -4.20254e-02, -7.80299e-02, 9.080999e-02, -5.752268e-02, 1.912507e-02, -2.129969e-04, -8.224367e-04, 0.0, 0.0),
    8: (0.0, -1.748117e-02, -1.648781e-02, -2.216618e-02, 9.115253e-02, -7.928899e-02, 3.333797e-02, -7.644853e-03, 9.210592e-04, -4.574249e-05),
    9: (-4.6, -4.754487e-02, 2.162668e-02, -2.887865e-02, 4.078847e-02, -2.425107e-02, 7.445778e-03, -1.26098e-03, 1.122233e-04, -4.10691e-06),
    10: (0.0, -2.811301e-03, -4.769532e-02, 1.665962e-02, 1.827636e-03, -2.679381e-03, 7.527842e-04, -1.03232e-04, 7.637359e-06, -2.61743e-07),
    11: (0.0, 6.393265e-02, -8.756304e-02, 4.030752e-02, -1.049712e-02, 1.740165e-03, -1.999273e-04, 1.664855e-05, -9.24068e-07, 2.464162e-08),
    12: (0.0, -8.704856e-02, 2.196503e-02, -2.756181e-03, 2.027897e-04, -8.016603e-06, 7.067856e-08, 5.850558e-09, -1.249598e-10, -1.479305e-12),
    13: (-12.47092, -6.468958e-02, 2.013024e-02, -2.998648e-03, -6.512143e-05, 9.292714e-05, -1.468296e-05, 1.118834e-06, -4.326534e-08, 6.799722e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10678021B2/example-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
