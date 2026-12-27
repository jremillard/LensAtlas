"""US7486328B2/example-4: miniature camera lens, 3 elements, 4.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.166, 0.57, (1.5318, 56)),  # 1
    (3.415, 0.34, None),
    (INF, 0.67, None),  # 3: stop
    (-0.975, 1.19, (1.5318, 56)),
    (-1.183, 0.1, None),  # 5
    (-14.827, 1.42, (1.583, 30)),
    (4.917, 0.2, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 0.455468, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.68632, 4.6198e-02, 2.2173e-02, 5.8007e-02, -6.3581e-02, 2.0088e-02),
    2: (0.23185, -8.0039e-03, 1.6438e-02, -6.1975e-02, 3.6836e-02, 0.0),
    4: (0.91535, -9.5458e-02, 3.003e-01, -6.6302e-01, 6.1422e-01, 0.0),
    5: (-3.0283, -1.2399e-01, 5.8553e-02, -3.4044e-02, 1.1351e-02, -2.1894e-03),
    6: (-49.926, 1.6288e-02, -4.2528e-04, -8.3924e-04, 1.868e-04, -1.2872e-05),
    7: (-6.5053, -5.9901e-02, 1.9001e-02, -3.7514e-03, 3.8067e-04, -1.5381e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7486328B2/example-4")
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
