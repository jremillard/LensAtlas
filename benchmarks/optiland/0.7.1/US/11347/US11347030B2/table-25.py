"""US11347030B2/table-25: miniature camera lens, 7 elements, 4.889 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.889 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.799, 0.515, (1.678, 55.3)),  # 1
    (7.957, 0.156, None),
    (INF, -0.116, None),  # 3: stop
    (8.824, 0.495, (1.545, 56)),
    (-38.936, 0.061, None),  # 5
    (4.785, 0.3, (1.671, 19.5)),
    (2.687, 0.584, None),
    (62.271, 0.458, (1.545, 56)),
    (-6.395, 0.3, None),
    (-1.624, 0.33, (1.671, 19.5)),  # 10
    (-2.198, 0.176, None),
    (2.137, 0.6, (1.545, 56)),
    (2.921, 0.63, None),
    (3.564, 0.574, (1.545, 56)),
    (1.969, 0.248, None),  # 15
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.589, None),
    (INF, -0.003659, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0, -2.87841e-02, 1.20615e-02, -2.44465e-02, 1.18127e-02, -1.63924e-03, 0.0, 0.0, 0.0),
    2: (0.0, -7.74463e-02, 1.28363e-02, 2.3684e-02, -1.49048e-02, 3.22003e-03, 0.0, 0.0, 0.0),
    4: (0.0, -3.2285e-02, -1.6039e-02, 7.76458e-02, -5.07699e-02, 1.27979e-02, -9.98944e-04, 0.0, 0.0),
    5: (0.0, 1.70938e-02, -1.63784e-02, -5.57964e-03, 4.23043e-03, -7.34848e-04, 8.74525e-05, 0.0, 0.0),
    6: (0.0, -6.96462e-02, 3.0036e-02, -1.11213e-02, 3.85523e-03, 1.27146e-03, -5.84598e-04, 0.0, 0.0),
    7: (0.0, -8.41529e-02, 5.68837e-02, -3.42487e-02, 2.10999e-02, -7.07483e-03, 1.16314e-03, 0.0, 0.0),
    8: (0.0, -3.8886e-02, -1.27338e-02, 3.64131e-03, -6.00617e-03, 1.75852e-03, 5.6539e-04, 0.0, 0.0),
    9: (0.0, -4.47361e-02, 4.72656e-02, -6.94547e-02, 5.11704e-02, -1.93692e-02, 2.99051e-03, 0.0, 0.0),
    10: (0.0, 9.00794e-02, -5.06815e-04, -3.69265e-02, 5.39105e-02, -2.94572e-02, 7.41675e-03, -7.16588e-04, 0.0),
    11: (0.0, 1.17886e-02, -3.59261e-03, 1.23897e-02, -9.22268e-03, 5.53239e-03, -1.76962e-03, 2.1052e-04, 0.0),
    12: (-1.0, -7.23946e-02, 1.63035e-02, -8.32292e-03, 2.27821e-03, -3.35075e-04, 3.00073e-05, -1.28586e-06, 0.0),
    13: (0.0, -1.61905e-02, -1.44504e-02, 4.9319e-03, -1.05531e-03, 1.38287e-04, -9.09815e-06, 1.96984e-07, 0.0),
    14: (-1.0, -1.37976e-01, 4.28089e-02, -8.45973e-03, 1.15443e-03, -1.00644e-04, 4.94238e-06, -1.03363e-07, 0.0),
    15: (-1.0, -1.47241e-01, 5.31172e-02, -1.60379e-02, 3.35399e-03, -4.40049e-04, 3.42149e-05, -1.43279e-06, 2.47956e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11347030B2/table-25")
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
