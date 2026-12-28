"""US8730594B2/table-3: miniature camera lens, 4 elements, 4.65 mm, f/2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.65 / 2.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.3095, 0.633, (1.5346, 56.2)),  # 1: stop
    (-19.7311, 0.039, None),
    (-50.0, 0.3, (1.6142, 25.6)),
    (2.5132, 0.856, None),
    (-1.0739, 0.388, (1.5441, 56)),  # 5
    (-0.9429, 0.03, None),
    (-95.0, 0.903, (1.5346, 56.2)),
    (3.027, 0.96, None),
    (INF, 0.2, (1.5168, 64.2)),
    (INF, 0.607483722, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -8.786e-03, 3.879e-02, -2.096e-01, 3.845e-01, -3.291e-01, 0.0, 0.0),
    2: (0.0, 5.58e-02, -1.608e-01, -3.442e-02, 6.956e-02, -1.361e-01, 9.906e-02, 0.0),
    3: (0.0, 1.228e-01, -2.021e-01, 3.262e-02, 1.796e-01, -5.564e-01, 7.903e-01, -2.849e-01),
    4: (-4.234, 1.741e-01, 2.556e-02, -1.799e-01, 5.624e-01, -3.864e-01, -1.414e-01, 5.274e-01),
    5: (0.0, 1.805e-01, -1.446e-01, 4.994e-01, 1.596e-01, -2.511e+00, 3.589e+00, -1.725e+00),
    6: (-3.137, -9.122e-02, 1.526e-01, 1.709e-02, -9.295e-02, 2.856e-02, 0.0, 0.0),
    7: (0.0, -1.083e-02, 2.998e-03, -1.529e-02, 1.985e-02, -1.053e-02, 2.437e-03, -2.052e-04),
    8: (-37.29, -7.49e-02, 2.594e-02, -7.823e-03, 2.068e-04, 5.297e-04, -1.282e-04, 8.08e-06),
    10: (-0.03442, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8730594B2/table-3")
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
