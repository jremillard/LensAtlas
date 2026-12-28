"""US7215492B2/example-4: miniature camera lens, 4 elements, 4.75 mm, f/3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.75 / 3.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.1, None),  # 1: stop
    (3.4, 0.95, (1.58913, 61.2)),
    (-53.442, 0.49, None),
    (10.504, 0.6, (1.583, 30)),
    (2.607, 0.36, None),  # 5
    (15.046, 1.41, (1.5318, 56)),
    (-1.556, 0.36, None),
    (5.353, 0.75, (1.583, 30)),
    (1.348, 0.6, None),
    (INF, 0.5, (1.51633, 64.1)),  # 10
    (INF, 0.663734, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (5.4358, -2.2598e-02, 7.0512e-03, -1.2423e-02, 0.0, 0.0),
    3: (-50.0, -4.2476e-03, 1.0331e-02, 0.0, 0.0, 0.0),
    4: (33.549, -5.9963e-02, 2.2155e-02, -1.3759e-03, 0.0, 0.0),
    5: (-10.525, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (50.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-4.343, -4.7424e-02, 1.5084e-02, -3.0154e-03, 4.1085e-04, 4.7479e-05),
    8: (-0.65973, -8.4731e-02, 1.4086e-02, -1.2273e-03, 7.2494e-05, -2.0434e-05),
    9: (-4.9281, -4.6516e-02, 8.3946e-03, -1.0675e-03, 6.7472e-05, -2.4651e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7215492B2/example-4")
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
