"""US10983310B2/embodiment-3: wide-angle lens, 6 elements, 2.787 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.787 / 2.19
HALF_FIELD = 46.87

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.649, None),  # 1: stop
    (-11.043, 0.248, (1.535, 56.115)),
    (7.42, 0.046, None),
    (130.019, 0.22, (1.671, 19.243)),
    (-28.901, 0.028, None),  # 5
    (1.758, 0.316, (1.619, 63.88)),
    (-30.482, 0.753, None),
    (-2.37, 0.292, (1.651, 21.523)),
    (-9.007, 0.117, None),
    (-4.243, 0.705, (1.535, 56.115)),  # 10
    (-0.867, 0.032, None),
    (1.005, 0.341, (1.535, 56.115)),
    (0.548, 1.22, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.045, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (76.354, -2.2935e-01, 2.8809e-01, -2.0809e-01, 2.6402e-02, 4.3007e-02, 5.8168e-03, -1.2761e-02),
    3: (-390.25, -3.2505e-01, 6.2948e-02, 2.7789e-01, -2.453e-01, -6.9982e-02, 2.251e-01, -9.8545e-02),
    4: (100.0, -2.7185e-02, -3.8249e-01, 2.6058e-01, 2.2435e-01, -1.5608e-01, -1.3927e-01, 9.1123e-02),
    5: (100.01, 1.4381e-02, -2.8638e-01, 9.6583e-02, 1.2058e-01, 6.0319e-01, -1.2287e+00, 6.1603e-01),
    6: (2.3319, -1.5881e-01, 6.6685e-02, -7.6392e-02, 3.1174e-01, -8.7992e-01, 2.0025e+00, -1.5298e+00),
    7: (-99.945, 2.447e-02, 6.6685e-02, -2.4183e-02, 4.7145e-02, 2.8126e-01, -6.7897e-02, 1.6162e-01),
    8: (0.22485, -1.7164e-01, 3.7417e-02, 1.2494e-01, 3.8403e-02, -1.355e-02, -4.2391e-02, 1.2879e-02),
    9: (27.952, -1.5359e-01, 1.0264e-01, -2.4548e-02, 8.9484e-03, 5.6102e-03, 4.7262e-03, -3.1189e-03),
    10: (7.1932, 1.2398e-01, -5.4228e-02, 1.7421e-02, 6.6182e-04, -1.3064e-03, 2.6768e-04, 2.5193e-05),
    11: (-4.0102, -6.7653e-02, 6.3348e-02, -7.4055e-03, -2.617e-03, 4.6845e-04, 4.808e-04, -1.8547e-04),
    12: (-3.298, -7.6416e-02, -4.5555e-04, 2.1451e-03, 1.7875e-04, -3.6971e-05, -1.0224e-05, 1.2812e-06),
    13: (-2.9163, -5.895e-02, 8.2184e-03, 8.2749e-05, -2.1691e-04, 9.4524e-06, 3.4539e-06, -3.124e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10983310B2/embodiment-3")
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
