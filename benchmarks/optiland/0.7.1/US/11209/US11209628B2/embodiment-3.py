"""US11209628B2/embodiment-3: miniature camera lens, 7 elements, 4.938 mm, f/1.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.938 / 1.55
HALF_FIELD = 38.485

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.603, None),  # 1: stop
    (2.078, 0.992, (1.5462, 55.82)),
    (5.719, 0.056, None),
    (3.838, 0.223, (1.6667, 20.53)),
    (3.32, 0.476, None),  # 5
    (-41.143, 0.331, (1.6667, 20.53)),
    (7.865, 0.062, None),
    (15.372, 0.501, (2.0499, 39.46)),
    (-43.648, 0.535, None),
    (3.281, 0.285, (1.6407, 23.82)),  # 10
    (2.17, 0.08, None),
    (2.269, 0.514, (1.5462, 55.82)),
    (3.745, 0.186, None),
    (2.502, 0.723, (2.0495, 41.39)),
    (2.001, 0.535, None),  # 15
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.56, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.32525, -3.7782e-03, -4.1412e-03, -1.2558e-04, 8.2577e-04, -7.9605e-04, 1.3543e-04, -2.4254e-05),
    3: (-56.31, -5.384e-02, 4.0248e-02, -1.8544e-02, 5.0695e-03, -1.4733e-03, 4.2732e-04, -5.7494e-05),
    4: (5.1415, -1.1208e-01, 7.3895e-02, -3.122e-02, 7.7249e-03, -1.8247e-04, -6.0566e-04, 2.1926e-04),
    5: (4.3041, -2.425e-02, -1.5043e-02, 6.206e-02, -8.511e-02, 6.6493e-02, -2.9581e-02, 5.6856e-03),
    6: (-151.89, -4.5586e-02, 7.3995e-02, -1.6122e-01, 1.7276e-01, -1.1437e-01, 4.1487e-02, -6.0295e-03),
    7: (-1191.2, -3.7592e-02, 1.079e-01, -2.0291e-01, 1.8581e-01, -9.9324e-02, 3.0616e-02, -3.9556e-03),
    8: (-557.28, -6.418e-02, 9.7137e-02, -1.0956e-01, 6.7073e-02, -1.9511e-02, 2.1709e-03, 2.0004e-05),
    9: (-539.96, -5.4031e-02, 4.0193e-02, -3.0672e-02, 1.1329e-02, 7.5661e-04, -1.499e-03, 2.681e-04),
    10: (-201.84, -2.5169e-03, -1.2921e-02, 3.9247e-02, -4.2038e-02, 1.8806e-02, -3.9166e-03, 3.1516e-04),
    11: (-23.116, -1.0869e-01, 5.5954e-02, 1.5262e-02, -3.2562e-02, 1.4378e-02, -2.6899e-03, 1.8699e-04),
    12: (-7.2967, 3.222e-02, -1.0482e-01, 9.0094e-02, -4.1308e-02, 9.8066e-03, -1.1591e-03, 5.5151e-05),
    13: (-272.91, 7.7436e-02, -1.2743e-01, 7.5823e-02, -2.5286e-02, 4.7345e-03, -4.5793e-04, 1.7775e-05),
    14: (-21.667, -1.5341e-01, 4.7203e-02, -4.9689e-03, -1.8014e-04, 8.6365e-05, -7.0808e-06, 1.911e-07),
    15: (-13.1, -8.6465e-02, 3.4953e-02, -8.2741e-03, 1.1681e-03, -9.6842e-05, 4.3827e-06, -8.4649e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209628B2/embodiment-3")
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
