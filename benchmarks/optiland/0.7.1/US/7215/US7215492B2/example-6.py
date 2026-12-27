"""US7215492B2/example-6: miniature camera lens, 4 elements, 4.62 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.62 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (2.149, 0.78, (1.58913, 61.2)),
    (7.609, 0.65, None),
    (-5.729, 0.6, (1.583, 30)),
    (4.687, 0.26, None),  # 5
    (15.498, 2.1, (1.5318, 56)),
    (-0.808, 0.1, None),
    (-108.526, 0.7, (1.583, 30)),
    (0.846, 1.0, None),
    (INF, 0.5, (1.51633, 64.1)),  # 10
    (INF, 0.192695, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (1.9569, -1.5345e-02, 2.8133e-03, -1.0105e-02, 0.0, 0.0),
    3: (45.533, -1.0444e-03, 4.024e-03, 0.0, 0.0, 0.0),
    4: (1.2936, -7.0797e-02, 4.5879e-03, -6.3505e-03, 0.0, 0.0),
    5: (-21.825, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (50.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.2038, -5.7612e-02, 1.931e-02, -4.146e-03, 3.0081e-04, 2.7275e-05),
    8: (-50.0, -1.8414e-02, 8.1939e-03, -1.7858e-03, 1.6382e-04, -4.9007e-06),
    9: (-6.2408, -2.8668e-02, 7.735e-03, -1.1599e-03, 6.7365e-05, -1.0856e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7215492B2/example-6")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
