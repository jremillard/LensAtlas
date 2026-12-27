"""US9541730B2/example-1: miniature camera lens, 7 elements, 7.18 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 7.18 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.137, 0.876, (1.5346, 56.1)),  # 1: stop
    (12.503, 0.082, None),
    (-525.874, 0.315, (1.6355, 24)),
    (8.206, 0.602, None),
    (-116.694, 0.856, (1.6355, 24)),  # 5
    (19.254, 0.464, None),
    (-4.712, 0.762, (1.5346, 56.1)),
    (-2.361, 0.105, None),
    (17.655, 0.51, (1.6355, 24)),
    (13.764, 0.279, None),  # 10
    (12.387, 0.483, (1.5346, 56.1)),
    (6.01, 0.418, None),
    (33.769, 0.5, (1.5346, 56.1)),
    (3.536, 0.2, None),
    (INF, 0.2, (1.5168, 64.2)),  # 15
    (INF, 1.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.269e-03, -1.041e-03, -6.082e-04, -1.066e-03, 5.675e-04, -3.136e-04, -1.053e-04),
    2: (0.0, -7.459e-02, 3.177e-02, -1.722e-04, -2.787e-03, -1.5e-03, -2.828e-04, 2.98e-04),
    3: (0.0, -7.996e-02, 6.597e-02, -5.343e-03, -3.986e-03, -6.224e-04, 5.17e-04, 8.386e-05),
    4: (0.0, -2.982e-02, 4.276e-02, -2.541e-03, -2.635e-03, 1.06e-03, 2.993e-04, 4.11e-04),
    5: (0.0, -5.158e-02, 2.715e-03, -1.639e-03, 1.341e-03, 8.514e-04, 5.026e-05, -3.478e-05),
    6: (0.0, -1.784e-02, 1.97e-03, 2.539e-04, -3.31e-04, -1.014e-04, 2.088e-04, -4.369e-05),
    7: (0.0, 2.912e-02, -7.102e-03, 5.929e-03, -2.531e-04, -3.26e-03, 1.78e-03, -3.061e-04),
    8: (0.0, 8.806e-03, 9.91e-03, -4.654e-04, -3.451e-03, 2.664e-03, -6.962e-04, 5.407e-05),
    9: (0.0, -3.991e-02, 8.162e-03, -5.35e-03, -9.445e-05, 9.071e-04, -2.112e-04, 1.218e-05),
    10: (0.0, -3.411e-02, -1.38e-03, -6.512e-05, 1.677e-05, 1.676e-05, 2.441e-06, -6.71e-07),
    11: (0.0, -3.657e-02, 9.329e-04, 1.629e-04, 1.382e-05, 2.057e-06, 3.601e-07, -8.717e-08),
    12: (0.0, -1.325e-02, -1.573e-04, -8.403e-05, -9.963e-07, -1.366e-06, -1.165e-07, 3.426e-08),
    13: (0.0, -2.772e-02, 7.343e-03, -1.33e-03, 1.028e-04, -1.21e-05, 1.664e-06, -7.563e-08),
    14: (0.0, -5.223e-02, 9.961e-03, -1.759e-03, 2.358e-04, -2.025e-05, 9.64e-07, -2.007e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9541730B2/example-1")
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
