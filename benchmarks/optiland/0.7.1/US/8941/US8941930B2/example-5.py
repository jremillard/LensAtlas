"""US8941930B2/example-5: miniature camera lens, 3 elements, 1.56 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.56 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.88, 0.329, (1.5351, 56.1)),  # 1: stop
    (84.278, 0.217, None),
    (-0.703, 0.298, (1.5351, 56.1)),
    (-0.779, 0.257, None),
    (0.511, 0.206, (1.5351, 56.1)),  # 5
    (0.448, 0.3, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-9.692, 1.634e+00, -8.463e+00, 3.312e+01, -1.021e+02, 1.954e+01, 0.0, 0.0),
    2: (0.0, -1.502e-01, -5.393e+00, -7.455e+00, 1.753e+02, -7.763e+02, 0.0, 0.0),
    3: (-1.565, -1.394e-01, -2.613e+01, 3.678e+02, -2.49e+03, 8.554e+03, -6.906e+03, -2.761e+04),
    4: (0.0, -1.057e+00, 1.187e+01, -6.495e+01, 2.81e+02, -3.047e+02, -4.977e+02, 6.221e+02),
    5: (-2.448, -1.301e+00, 2.661e+00, -4.384e+00, 4.78e+00, -2.619e+00, 5.12e-01, 0.0),
    6: (-2.23, -9.976e-01, 1.557e+00, -1.408e+00, 2.184e-01, 5.681e-01, -3.095e-01, 1.956e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8941930B2/example-5")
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
