"""US8792186B2/example-2: miniature camera lens, 3 elements, 1.68 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.68 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.135, 0.351, (1.5351, 56.1)),  # 1: stop
    (-117.527, 0.442, None),
    (-0.959, 0.281, (1.5351, 56.1)),
    (-0.899, 0.005, None),
    (0.651, 0.324, (1.5351, 56.1)),  # 5
    (0.539, 0.27, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.34, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.069, 2.647e-02, 1.627e+00, -2.567e+01, 6.528e+01, 6.762e+01, 6.679e+02, 0.0),
    2: (-1596000.0, 1.385e-01, -4.499e+00, 1.158e+01, -2.136e+01, 5.638e+01, -1.319e+02, 0.0),
    3: (-20.67, -7.233e-02, 6.855e+00, -9.09e+01, 4.875e+02, -1.482e+03, 2.737e+03, -2.398e+03),
    4: (0.822, 1.261e+00, -2.709e+00, 8.778e-01, 1.052e+01, 6.771e+00, 1.332e+01, -1.343e+01),
    5: (-3.221, -9.481e-01, -7.728e-01, 4.424e-01, 2.333e+00, -1.579e-01, -1.13e+00, -4.095e-01),
    6: (-2.418, -1.019e+00, 9.923e-01, -5.627e-01, -3.929e-02, -1.231e-01, 5.042e-01, -3.064e-01),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8792186B2/example-2")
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
