"""US9383553B2/example-2: miniature camera lens, 7 elements, 6.037 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.037 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.5693, 0.79, (1.6893, 53.08)),  # 1
    (36.114, 0.102, None),
    (INF, 0.15, None),  # 3: stop
    (-105.6986, 0.5, (1.63351, 23.63)),
    (6.81581, 0.288, None),  # 5
    (7.04456, 0.674, (1.54492, 55.89)),
    (75.0606, 0.224, None),
    (98.16887, 0.5, (1.63351, 23.63)),
    (7.37772, 0.483, None),
    (-59.77147, 1.124, (1.54492, 55.89)),  # 10
    (-3.24728, 0.15, None),
    (4.55972, 0.65, (1.63351, 23.63)),
    (7.07563, 0.33, None),
    (13.2591, 0.555, (1.54492, 55.89)),
    (2.07346, 0.612, None),  # 15
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.667, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-6.6268818, -1.0313686e-03, 1.8850472e-02, -1.6959714e-02, 2.7373124e-02, -3.4972674e-02, 2.1715579e-02, -6.4650587e-03, 4.1349079e-04),
    2: (41.777579, 2.3478891e-03, -2.7938943e-02, 2.7868206e-02, -4.889156e-02, 6.6805172e-02, -5.4897905e-02, 2.3161561e-02, -4.0767414e-03),
    4: (-50.999193, -2.4660296e-04, -2.706654e-02, 6.9015878e-03, -4.9534393e-03, 5.3486046e-02, -6.3020997e-02, 2.9672448e-02, -5.1550744e-03),
    5: (8.2503128, 6.6643018e-03, -8.2808874e-02, 1.3419686e-01, -2.2209125e-01, 2.6701993e-01, -1.8296623e-01, 6.4772061e-02, -9.3178906e-03),
    6: (-34.685109, 9.1275119e-04, -2.9328335e-02, 3.0132701e-02, -5.1160746e-02, 4.282837e-02, -2.7798293e-02, 1.2614073e-02, -3.1239376e-03),
    7: (28.385898, -1.3240926e-02, 4.3014508e-02, -2.35232e-01, 4.4718667e-01, -4.6606386e-01, 2.6407846e-01, -7.8128762e-02, 9.0855815e-03),
    8: (-50.992654, -1.6204471e-03, -8.0139768e-02, -5.5285811e-02, 1.3360824e-01, -7.7639855e-02, 1.7398169e-03, 9.5815443e-03, -1.6456323e-03),
    9: (4.9199669, -1.9838951e-03, -6.5165576e-02, -4.9442736e-02, 1.0660864e-01, -7.0582105e-02, 2.0789982e-02, -2.8452448e-03, 3.7588836e-04),
    10: (43.454767, -1.4755284e-04, 6.2478139e-03, -9.8549438e-03, -2.5590095e-03, 4.8991048e-03, -1.6478233e-03, -2.0497499e-04, 1.2893921e-04),
    11: (0.0, -7.8043644e-02, 6.2606467e-02, -1.1125546e-02, -9.1793373e-03, 6.4372766e-03, -6.3624382e-04, -3.1469623e-04, 6.0785443e-05),
    12: (0.0, -9.625816e-02, 4.8276967e-02, -2.2144093e-02, -4.1619718e-03, 3.3119934e-03, -2.5653499e-04, -6.7470551e-05, 1.1917363e-05),
    13: (0.9629975, -7.1328775e-02, 5.7603016e-02, -3.4996691e-02, 5.3854754e-04, 3.7858664e-03, -4.8861665e-04, -1.145501e-04, 1.9315606e-05),
    14: (3.5909177, -4.6308333e-02, -7.7893305e-02, 5.0908432e-02, -5.3816421e-03, -2.8444092e-03, 9.0245719e-04, -9.1661966e-05, 2.6800262e-06),
    15: (-6.7538716, -9.4299162e-03, -5.8837733e-02, 3.9262387e-02, -7.5515414e-03, -1.0009668e-03, 5.8774573e-04, -8.0558007e-05, 3.7715606e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383553B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
