"""US11460679B2/example-3: wide-angle lens, 5 elements, 1.09 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 1.09 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (10.8693, 1.5784, (1.773, 49.61)),  # 1
    (2.3321, 2.4507, None),
    (28.0, 0.7, (1.535, 56.11)),
    (1.4945, 0.7363, None),
    (15.0, 1.1771, (1.921, 23.95)),  # 5
    (-5.0429, 1.0395, None),
    (INF, 0.5554, None),  # 7: stop
    (2.4566, 1.4223, (1.535, 56.11)),
    (-0.9795, 0.05, None),
    (-0.8697, 0.4, (1.661, 20.37)),  # 10
    (-1.6934, 0.2, None),
    (INF, 0.61, (1.517, 64.17)),
    (INF, 1.9801, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.911302e-02, 1.041511e-02, -1.415962e-03, -3.014215e-04, 1.354567e-04, -1.321812e-05, 0.0),
    4: (0.0, -7.765487e-02, 4.429496e-02, -1.132025e-01, 1.526696e-01, -1.186988e-01, 4.690625e-02, -7.587189e-03),
    8: (0.0, 2.24582e-03, -1.320357e-02, -6.849677e-04, -1.080274e-02, 3.832315e-03, 0.0, 0.0),
    9: (-0.6, 1.951324e-01, -7.969125e-02, 6.33184e-02, -2.788741e-02, 5.472374e-03, 1.159475e-04, 0.0),
    10: (-0.9240279, 1.980397e-01, -1.003997e-01, 1.395869e-01, -9.640108e-02, 3.454258e-02, -5.345426e-03, 0.0),
    11: (-0.5971269, 8.490239e-02, -1.517091e-02, 4.481158e-02, -2.579547e-02, 9.553831e-03, -1.952377e-03, -6.293644e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11460679B2/example-3")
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
