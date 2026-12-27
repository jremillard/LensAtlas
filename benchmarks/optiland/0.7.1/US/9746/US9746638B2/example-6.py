"""US9746638B2/example-6: camera lens, 13 elements, 1 mm, f/2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14
EPD = 1 / 2.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.61934, 0.093, (1.84666, 23.78)),  # 1
    (1.72334, 0.005, None),
    (0.43604, 0.041, (1.48749, 70.24)),
    (0.27712, 0.195, None),
    (-0.92133, 0.033, (1.89286, 20.36)),  # 5
    (1.01512, 0.012, None),
    (3.06084, 0.039, (1.95375, 32.32)),
    (-0.77461, 0.111, None),
    (-0.27896, 0.045, (1.69895, 30.13)),
    (23.75973, 0.092, (1.72916, 54.68)),  # 10
    (-0.3546, 0.003, None),
    (2.50792, 0.033, (1.883, 40.76)),
    (-1.06703, 0.003, None),
    (INF, 0.081, None),  # 14: stop
    (-3.27219, 0.033, (1.90366, 31.31)),  # 15
    (0.7876, 0.013, None),
    (-11.67494, 0.033, (2.10205, 16.77)),
    (-1.78157, 0.696, None),
    (-1.64036, 0.033, (1.816, 46.62)),
    (-0.82667, 0.003, None),  # 20
    (-115.22976, 0.033, (1.804, 46.58)),
    (-1.56241, 0.003, None),
    (1.27176, 0.038, (1.497, 81.54)),
    (6.57624, 0.003, None),
    (0.56978, 0.033, (1.48749, 70.24)),  # 25
    (0.41379, 0.366, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (2831.6868, 7.013949e+00, 8.5714585e+01, -4.1131414e+02, 2.2178514e+04),
    18: (-187.73334, 2.791437e+00, 1.7878428e+02, -2.0318768e+03, 4.1310586e+04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9746638B2/example-6")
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
