"""US7218461B2/example-8: miniature camera lens, 3 elements, 3.86 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.171, 0.93, (1.51633, 64.1)),  # 1
    (2.479, 0.18, None),
    (INF, 0.5, None),  # 3: stop
    (-0.722, 0.55, (1.5318, 56)),
    (-0.722, 0.35, None),  # 5
    (-5.839, 0.89, (1.583, 30)),
    (15.726, 0.5, None),
    (INF, 0.09, (1.7415, 14.7)),
    (INF, 0.634936, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.11297, 1.8353e-02, -3.5559e-04, 9.0423e-03, 1.0582e-01, -1.9049e-01, 1.1853e-01),
    2: (5.2909, -2.8948e-02, 1.5098e-01, -1.0492e+00, 3.36e+00, -3.1224e+00, 0.0),
    4: (0.39847, -1.6068e-01, 7.4006e-01, -7.5813e-01, -2.9168e+00, 2.3551e+00, 0.0),
    5: (-1.6053, -3.0156e-01, 3.207e-03, 1.0585e-04, -3.4257e-02, -3.653e-01, 0.0),
    6: (5.8134, 6.5464e-02, -2.2505e-02, 5.3411e-04, 3.1387e-04, 1.6295e-04, -3.6864e-05),
    7: (50.0, -7.1324e-02, 2.4613e-02, -6.7158e-03, 4.4484e-04, 8.2289e-05, -1.3785e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7218461B2/example-8")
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
