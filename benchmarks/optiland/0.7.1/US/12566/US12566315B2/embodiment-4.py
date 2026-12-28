"""US12566315B2/embodiment-4: telephoto lens, 4 elements, 11.701 mm, f/3.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 11.701 / 3.44
HALF_FIELD = 9.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.526, None),  # 1: stop
    (2.915, 1.7, (1.5444, 55.82)),
    (-29.117, 0.109, None),
    (-64.466, 0.43, (1.64, 23.54)),
    (3.785, 1.882, None),  # 5
    (10.702, 0.42, (1.5444, 55.82)),
    (5.739, 0.05, None),
    (3.407, 1.159, (1.661, 20.53)),
    (4.148, 4.011, None),
    (INF, 0.21, (1.5168, 64.17)),  # 10
    (INF, 1.08, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.86629, -4.0252e-03, -4.021e-03, 6.3019e-03, -5.5064e-03, 2.4055e-03, -4.7397e-04, -1.2078e-05, 2.0115e-05, -2.3523e-06),
    3: (-200.0, 4.2276e-02, -1.5231e-01, 3.7212e-01, -4.9249e-01, 3.8358e-01, -1.8195e-01, 5.1703e-02, -8.0655e-03, 5.2605e-04),
    4: (200.04, 2.9384e-02, -1.4687e-01, 3.7569e-01, -5.1904e-01, 4.2335e-01, -2.1039e-01, 6.2649e-02, -1.0247e-02, 7.014e-04),
    5: (-14.578, 2.6954e-02, -5.3088e-02, 1.354e-01, -2.2759e-01, 2.3823e-01, -1.5378e-01, 5.9591e-02, -1.2643e-02, 1.1136e-03),
    6: (-186.75, 6.6438e-02, -1.4436e-01, 3.8228e-01, -7.8694e-01, 1.1164e+00, -1.0299e+00, 5.8347e-01, -1.8369e-01, 2.4571e-02),
    7: (15.74, 7.9002e-02, -5.1426e-01, 1.7254e+00, -3.5999e+00, 4.973e+00, -4.4668e+00, 2.4729e+00, -7.6115e-01, 9.9194e-02),
    8: (0.65999, 1.3859e-02, -3.6572e-01, 1.3305e+00, -2.8453e+00, 3.9437e+00, -3.5115e+00, 1.9169e+00, -5.8028e-01, 7.4289e-02),
    9: (-56.971, 7.6119e-02, -1.6564e-01, 3.2367e-01, -5.1591e-01, 5.8613e-01, -4.4451e-01, 2.1166e-01, -5.6872e-02, 6.5477e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12566315B2/embodiment-4")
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
