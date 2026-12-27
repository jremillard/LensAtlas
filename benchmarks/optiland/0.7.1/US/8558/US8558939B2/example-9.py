"""US8558939B2/example-9: miniature camera lens, 3 elements, 3.74 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2  # not given in the patent
EPD = 3.74 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1
    (INF, -0.23, None),  # 2: stop
    (1.031, 0.76, (1.5831, 59.4)),
    (1.815, 0.39, None),
    (-6.508, 0.55, (1.8136, 25.7)),  # 5
    (100.0, 0.44, None),
    (3.804, 0.81, (1.5831, 59.4)),
    (3.046, 0.16, None),
    (INF, 0.21, (1.5163, 64.1)),
    (INF, 0.18, None),  # 10
    (INF, 0.5, (1.4714, 65.2)),
    (INF, 0.11, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.083742, 2.882e-02, 3.5302e-02, 1.0084e-02, 2.1654e-01, -3.5497e-01, 3.7766e-01, 0.0),
    4: (6.5516, -1.0869e-04, 7.4388e-02, -6.9925e-02, 1.3838e-01, -8.3688e-01, 5.2217e+00, 0.0),
    5: (1.0808, -1.4007e-01, -2.3281e-02, -2.0583e-01, 9.6312e-01, -1.7639e+00, -3.3155e+00, 7.9428e+00),
    6: (50.0, -1.1323e-01, 1.2099e-01, -1.2418e-02, -6.73e-02, -1.1616e-02, 1.1705e-01, -6.5573e-02),
    7: (-45.758, -1.3068e-01, 3.5225e-02, -2.8495e-03, 1.4438e-03, 1.0222e-03, -5.7854e-04, 2.6718e-05),
    8: (-8.1991, -1.0799e-01, 3.159e-02, -1.1586e-02, 1.3679e-03, 3.0087e-04, -1.1763e-04, 1.259e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8558939B2/example-9")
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
