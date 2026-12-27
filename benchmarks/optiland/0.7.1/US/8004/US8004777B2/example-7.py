"""US8004777B2/example-7: miniature camera lens, 4 elements, 3.43 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.43 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.846, 0.54, (1.5447, 56.2)),
    (-2.707, 0.05, None),
    (2.04, 0.35, (1.632, 23.4)),
    (1.105, 0.431, None),  # 5
    (-2.79, 0.485, (1.5447, 56.2)),
    (-1.515, 0.812, None),
    (2.119, 0.4, (1.5305, 55.7)),
    (1.16, 0.6, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.287206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-5.25611, -5.26585e-02, -1.13497e-01, 1.00133e-01, -2.27626e-01, 0.0),
    3: (-0.0468074, -7.92344e-02, -1.08143e-03, 3.54004e-02, -1.68299e-01, 0.0),
    4: (-7.86763, -2.21273e-02, 4.35334e-02, 5.65259e-02, -7.34349e-02, 0.0),
    5: (-2.04449, -4.75591e-03, 3.81257e-02, 6.31017e-02, -7.02867e-02, 0.0),
    6: (-1.44366, 1.2821e-01, 1.26354e-02, 1.5511e-01, -1.22625e-01, 0.0),
    7: (-1.93965, 2.08326e-02, 3.95803e-02, 7.05336e-02, 1.71742e-03, -2.8123e-02),
    8: (-30.0, -1.49172e-01, 8.6536e-02, -2.8572e-02, 5.63628e-03, -4.85553e-04),
    9: (-6.41147, -1.16228e-01, 4.78742e-02, -1.38823e-02, 1.87857e-03, -9.2753e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-7")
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
