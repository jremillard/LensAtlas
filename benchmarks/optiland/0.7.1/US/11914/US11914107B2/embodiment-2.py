"""US11914107B2/embodiment-2: miniature camera lens, 9 elements, 6.734 mm, f/1.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.734 / 1.7
HALF_FIELD = 41.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.772, None),  # 1: stop
    (2.949, 0.753, (1.5444, 56.43)),
    (4.771, 0.086, None),
    (5.491, 0.44, (1.5444, 56.43)),
    (17.913, 0.094, None),  # 5
    (5.643, 0.3, (1.68, 18.4)),
    (3.846, 0.683, None),
    (22.468, 0.46, (1.5444, 56.43)),
    (23.864, 0.298, None),
    (35.04, 0.388, (1.5444, 56.43)),  # 10
    (-9.561, 0.133, None),
    (-6.013, 0.38, (1.6023, 28.29)),
    (-16.027, 0.381, None),
    (-9.89, 0.4, (1.68, 18.4)),
    (-14.317, 0.055, None),  # 15
    (3.632, 0.688, (1.5444, 56.43)),
    (135.385, 1.373, None),
    (-9.894, 0.651, (1.5444, 56.43)),
    (3.747, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.082647, -2.2895e-04, 1.9341e-04, -5.5016e-05, 1.8974e-05, -3.4761e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-4.6172, -9.9061e-04, -3.0477e-03, -4.7415e-04, 7.5257e-04, -2.2022e-04, 3.6163e-05, -2.804e-06, 0.0, 0.0),
    4: (-8.9094, 4.0072e-03, -4.1842e-03, -5.7119e-05, 6.9384e-04, -1.6257e-04, 1.5451e-05, 0.0, 0.0, 0.0),
    5: (10.0, 1.7785e-04, 2.8142e-03, -1.4245e-03, 3.747e-04, -4.3293e-06, -1.8196e-05, 3.5845e-06, 0.0, 0.0),
    6: (-2.9423, -2.1922e-02, 8.5462e-03, -3.0503e-03, 4.8419e-04, 2.5413e-05, -9.7738e-06, 0.0, 0.0, 0.0),
    7: (1.5221, -2.4612e-02, 6.1245e-03, -1.5242e-03, 6.9679e-05, 9.5702e-05, -1.0962e-05, 0.0, 0.0, 0.0),
    8: (10.0, -1.3189e-02, 2.8398e-03, -3.2508e-03, 1.3494e-03, -4.1694e-04, 6.1367e-05, -9.5712e-07, 0.0, 0.0),
    9: (9.6991, -2.4589e-02, 1.1477e-02, -1.0384e-02, 5.263e-03, -1.6775e-03, 2.6425e-04, -1.4377e-05, 0.0, 0.0),
    10: (-0.11655, -3.1012e-02, -7.6875e-03, 1.2102e-02, -1.3425e-02, 7.6263e-03, -2.2864e-03, 3.4764e-04, -2.0946e-05, 0.0),
    11: (4.8732, 1.9503e-02, -5.7586e-02, 3.6465e-02, -1.6633e-02, 5.7638e-03, -1.2765e-03, 1.5254e-04, -7.3765e-06, 0.0),
    12: (0.5669, 4.4584e-02, -7.3886e-02, 4.9637e-02, -1.876e-02, 4.5639e-03, -7.3649e-04, 7.6515e-05, -4.6323e-06, 1.2317e-07),
    13: (5.8386, -1.579e-03, -3.4403e-02, 3.0398e-02, -1.3517e-02, 3.5213e-03, -5.5007e-04, 5.0648e-05, -2.5379e-06, 5.3448e-08),
    14: (5.9862, 2.8601e-03, -1.2857e-03, 2.4792e-03, -1.664e-03, 4.933e-04, -8.0303e-05, 7.5744e-06, -3.8971e-07, 8.4508e-09),
    15: (10.0, -9.985e-03, 8.075e-03, -2.8295e-03, 4.452e-04, -3.025e-05, 6.6053e-08, 9.713e-08, -3.7848e-09, 1.3696e-11),
    16: (-0.64852, -9.6338e-03, -2.3422e-03, 9.4538e-04, -1.616e-04, 1.4361e-05, -7.0404e-07, 1.8757e-08, -2.3829e-10, 8.8307e-13),
    17: (-10.0, 2.5206e-02, -1.2088e-02, 3.0323e-03, -4.5045e-04, 4.068e-05, -2.2543e-06, 7.4787e-08, -1.3605e-09, 1.0408e-11),
    18: (-10.0, -3.2123e-02, 3.3243e-03, 5.5262e-05, -3.2632e-05, 2.8975e-06, -1.403e-07, 4.1191e-09, -6.8863e-11, 5.0121e-13),
    19: (-0.91002, -3.529e-02, 5.7572e-03, -7.2292e-04, 6.6416e-05, -4.2445e-06, 1.7891e-07, -4.7152e-09, 7.0457e-11, -4.5602e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11914107B2/embodiment-2")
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
