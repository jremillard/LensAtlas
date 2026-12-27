"""US8654242B2/example-15: miniature camera lens, 5 elements, 3.834 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.834 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.864, 0.54, (1.5447, 56.15)),
    (83.306, 0.05, None),
    (2.997, 0.3, (1.632, 23.41)),
    (1.481, 0.604, None),  # 5
    (12.22, 1.043, (1.5447, 56.15)),
    (-2.232, 0.286, None),
    (-1.841, 0.6, (1.583, 29.9)),
    (-0.988, 0.167, None),
    (-12.155, 0.5, (1.583, 29.9)),  # 10
    (1.087, 0.6, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.209, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.47074, 1.3827e-02, 2.7706e-02, 8.7401e-03, 4.1316e-03, 9.1486e-03, -1.3236e-02),
    3: (30.0, 5.4904e-02, 4.1399e-02, 3.1375e-02, 1.1703e-01, -2.1565e-01, 1.3145e-01),
    4: (-3.1078, -8.6803e-02, 5.0654e-02, 4.338e-03, 1.3106e-02, -3.0471e-02, 9.3149e-03),
    5: (-3.3921, -8.6012e-03, 2.1701e-02, -2.2325e-02, 3.9548e-02, -3.5315e-02, 1.3109e-02),
    6: (30.0, -8.804e-04, -1.075e-02, 1.0262e-02, -3.5264e-03, 5.5161e-04, 8.1402e-06),
    7: (-0.24882, 5.8941e-03, -9.1961e-03, 3.1482e-03, 1.946e-03, -1.0809e-03, 2.3742e-04),
    8: (-0.093573, 8.4262e-03, 2.4177e-02, 3.2111e-03, -2.3055e-03, -3.4532e-05, 1.0951e-04),
    9: (-3.8208, -8.3132e-02, 5.2797e-02, -9.4049e-03, 1.2828e-03, -3.3834e-04, 4.295e-05),
    10: (16.256, -7.6116e-02, 1.4095e-02, 1.0847e-03, -8.163e-04, 2.3551e-04, -2.8127e-05),
    11: (-6.5072, -5.4925e-02, 1.6671e-02, -4.2152e-03, 6.3281e-04, -4.4359e-05, 8.6658e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-15")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
