"""US11841486B2/example-16: camera lens, 15 elements, 33.489 mm, f/1.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 33.489 / 1.03

ROWS = [  # radius, thickness, (index, Abbe number)
    (-297.13714, 7.166, (1.8707, 40.73)),  # 1
    (-85.86719, 1.0, None),
    (-73.16221, 2.0, (1.74077, 27.79)),
    (42.66024, 7.413, None),
    (392.24356, 6.462, (1.8707, 40.73)),  # 5
    (-146.0192, 4.0, None),
    (-66.16556, 1.86, (1.72825, 28.46)),
    (51.18899, 11.866, (2.1042, 17.02)),
    (-245.64485, 0.2, None),
    (77.22649, 15.828, (1.883, 40.8)),  # 10
    (-47.49919, 2.02, (1.98613, 16.48)),
    (-198.94323, 6.714, None),
    (55.79899, 6.0, (1.92286, 20.88)),
    (1076.94076, 0.25, None),
    (30.39757, 10.286, (1.5941, 60.47)),  # 15
    (-49.75521, 1.55, (1.92286, 20.88)),
    (20.04359, 5.5, None),
    (INF, 5.642, None),  # 18: stop
    (-22.24985, 1.51, (1.5927, 35.31)),
    (30.4445, 8.452, (1.90043, 37.37)),  # 20
    (-37.69952, 0.27, None),
    (87.14518, 3.5, (1.83481, 42.72)),
    (-62.14252, 2.0, None),
    (-134.06447, 3.01, (1.64, 60.08)),
    (-34.88724, 1.0, (1.65412, 39.68)),  # 25
    (-129.28425, 12.064, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -5.8591082e-06, 8.0450854e-09, -1.8982768e-10, 6.8830323e-13, -2.8216339e-15),
    23: (0.0, 2.887281e-06, -1.4218337e-08, 4.2017521e-11, -2.596832e-13, -1.0662872e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11841486B2/example-16")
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
