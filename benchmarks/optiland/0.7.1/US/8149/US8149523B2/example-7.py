"""US8149523B2/example-7: miniature camera lens, 4 elements, 3.94 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.94 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.008, 0.558, (1.4974, 81.2)),
    (21.721, 0.163, None),
    (2.27, 0.35, (1.9227, 18.9)),
    (1.677, 0.746, None),  # 5
    (-21.391, 0.902, (1.5305, 55.7)),
    (-1.813, 0.533, None),
    (2.343, 0.466, (1.5305, 55.7)),
    (1.016, 0.55, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.439041, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.093391, -1.0323e-03, -1.2351e-02, 2.6007e-02, -2.2452e-02, 0.0),
    3: (-30.0, -5.7819e-02, 8.0889e-02, -1.2372e-02, -3.1942e-02, 1.112e-02),
    4: (-5.222, -2.2586e-02, 2.6655e-02, 3.7551e-02, -2.6833e-02, 0.0),
    5: (-1.9102, -1.0494e-02, 1.8284e-02, 1.4111e-02, 3.0821e-02, -2.7893e-02),
    6: (-30.0, -2.6855e-03, 2.5176e-02, -2.4321e-02, 1.0912e-02, -1.676e-03),
    7: (-0.59368, 1.9394e-02, 1.4763e-02, -3.2041e-03, 1.8591e-03, -4.0152e-04),
    8: (-30.0, -1.3194e-01, 4.542e-02, -6.3441e-03, 3.9685e-04, -8.4042e-06),
    9: (-5.3652, -6.2261e-02, 1.5885e-02, -2.928e-03, 3.2219e-04, -1.4313e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8149523B2/example-7")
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
