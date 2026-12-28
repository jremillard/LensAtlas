"""US10288847B1/embodiment-2: miniature camera lens, 6 elements, 3.82 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.82 / 2.1
HALF_FIELD = 38.275

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.076, None),  # 1: stop
    (2.2736, 0.23, (1.8052, 25.46)),
    (1.5218, 0.03, None),
    (1.4546, 0.551, (1.5445, 55.99)),
    (-8.3284, 0.581, None),  # 5
    (-10.4949, 0.23, (1.6713, 19.24)),
    (-132.6813, 0.259, None),
    (-1.1709, 0.407, (1.5449, 55.93)),
    (-1.846, 0.03, None),
    (2.3673, 0.761, (1.5352, 56.09)),  # 10
    (-2.5848, 0.602, None),
    (-2.8182, 0.35, (1.5352, 56.09)),
    (2.0523, 0.225, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.2621, -3.1023e-02, -1.6426e-02, -1.8543e-02, -1.0051e-01, 2.1601e-01, -1.8051e-01, 5.8114e-02),
    3: (-9.0567, 5.2055e-03, 4.625e-02, -2.905e-01, 3.6879e-01, -3.1703e-01, 1.7295e-01, -4.0462e-02),
    4: (-9.3097, 1.2477e-01, 3.1457e-02, -1.1026e-01, 1.2234e-01, -5.9847e-02, 3.1589e-02, -1.5531e-02),
    5: (66.41, -2.7569e-02, 3.3801e-02, 2.7468e-02, -2.9917e-02, 2.6134e-01, -3.7486e-01, 1.622e-01),
    6: (98.822, -2.7183e-01, -5.4804e-02, 1.4501e-01, -4.5652e-02, 3.7673e-03, 3.6989e-02, -3.3482e-02),
    7: (-76.33, -1.8017e-01, 2.7279e-02, 1.2334e-04, 1.2094e-02, -7.6207e-04, -1.4211e-03, 3.4595e-03),
    8: (-0.41608, 4.0704e-01, -2.6179e-01, 5.5014e-02, 1.0542e-02, -9.5679e-03, -1.5861e-02, 1.3253e-02),
    9: (-8.8648, -3.7415e-02, -1.2717e-02, 5.4912e-03, -5.4645e-03, -2.0607e-03, 9.3432e-04, 5.0584e-04),
    10: (0.65108, -9.8562e-02, 3.1424e-02, -1.7513e-02, 2.7266e-03, 5.0141e-05, -5.8889e-05, -3.0313e-06),
    11: (0.62266, 8.6333e-02, -3.2216e-02, 4.0282e-03, 3.7922e-04, 2.0849e-05, -8.0094e-07, -7.9753e-07),
    12: (-0.24184, -8.6194e-02, 2.039e-02, 1.4017e-03, -2.2993e-04, -2.575e-05, -2.9089e-06, -5.3957e-07),
    13: (-12.665, -5.3527e-02, 1.257e-02, -1.1738e-03, -3.7089e-05, 2.6704e-06, 2.1332e-06, -2.1053e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10288847B1/embodiment-2")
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
