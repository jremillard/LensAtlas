"""US12158564B2/table-17: wide-angle lens, 5 elements, 1.964 mm, f/2.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.964 / 2.29
HALF_FIELD = 52.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.052, None),  # 1: stop
    (3.509, 0.288, (1.5444, 55.95)),
    (-117.608, 0.192, None),
    (5.461, 0.619, (1.5444, 55.95)),
    (-5.461, 0.207, None),  # 5
    (-1.452, 0.207, (1.67, 19.24)),
    (-3.954, 0.032, None),
    (-1.85, 0.372, (1.5444, 55.95)),
    (-0.727, 0.03, None),
    (1.004, 0.358, (1.5346, 56.12)),  # 10
    (0.785, 0.672, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.371, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-96.84, 1.7209e-01, -5.0767e+00, 9.4671e+01, -1.3097e+03, 1.1576e+04, -6.4681e+04, 2.2118e+05, -4.2177e+05, 3.4262e+05),
    3: (-98.955, -4.5398e-01, 1.3984e+00, -2.2145e+01, 1.7222e+02, -8.0504e+02, 2.2208e+03, -3.2575e+03, 1.8373e+03, 2.5674e+02),
    4: (49.542, -1.5644e-01, -2.6326e+00, 2.2017e+01, -1.2942e+02, 4.8246e+02, -1.1627e+03, 1.7805e+03, -1.581e+03, 6.1747e+02),
    5: (-134.48, -7.0624e-01, 3.5718e+00, -1.7957e+01, 5.9222e+01, -1.3814e+02, 2.1793e+02, -2.1404e+02, 1.1533e+02, -2.5566e+01),
    6: (1.1783, -2.0929e+00, 5.086e+00, 1.5373e+01, -1.294e+02, 3.7992e+02, -6.1448e+02, 5.776e+02, -2.964e+02, 6.4586e+01),
    7: (2.9529, -1.0858e+00, 1.9601e+00, 1.3302e+00, -1.75e+01, 4.6486e+01, -6.4133e+01, 4.9549e+01, -2.0195e+01, 3.3754e+00),
    8: (-29.911, 1.2511e+00, -3.3674e+00, 6.8641e+00, -1.0739e+01, 1.1628e+01, -8.184e+00, 3.5429e+00, -8.5234e-01, 8.6509e-02),
    9: (-6.7737, -3.0637e-02, 1.8028e+00, -3.914e+00, 3.5751e+00, -1.38e+00, -3.0612e-02, 2.0445e-01, -6.28e-02, 6.2356e-03),
    10: (-2.4868, 6.7273e-01, -2.3165e+00, 3.9773e+00, -4.5879e+00, 3.2614e+00, -1.3873e+00, 3.4427e-01, -4.5967e-02, 2.552e-03),
    11: (-2.212, 3.7014e-01, -9.0619e-01, 8.5166e-01, -4.7556e-01, 1.7126e-01, -4.0115e-02, 5.9021e-03, -4.9517e-04, 1.8047e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12158564B2/table-17")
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
