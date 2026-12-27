"""US7688523B2/example-6: miniature camera lens, 4 elements, 5.78 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.593, 1.4, (1.5318, 56)),
    (-2.732, 0.22, None),
    (-5.977, 0.55, (1.6147, 25.6)),
    (3.337, 0.71, None),  # 5
    (3.072, 0.68, (1.6147, 25.6)),
    (5.148, 1.07, None),
    (2.977, 0.97, (1.5318, 56)),
    (1.986, 0.8, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.407508, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.504986, -1.82428e-02, -4.70154e-03, -2.69071e-03, 0.0, 0.0),
    3: (-4.64024, -3.27464e-02, 8.81743e-03, -3.99579e-03, 0.0, 0.0),
    4: (12.2431, -1.19046e-02, 4.09868e-02, -1.39908e-02, 2.20502e-03, 0.0),
    5: (0.493645, -4.52343e-02, 3.88576e-02, -1.4695e-02, 4.18316e-03, -6.00899e-04),
    6: (-3.36018, -6.74829e-03, 2.2585e-03, -8.5334e-04, 8.049e-05, 1.123e-06),
    7: (-30.0, 7.23468e-03, -1.9593e-04, -6.57004e-04, 7.4816e-05, -1.735e-06),
    8: (-8.95344, -4.42224e-02, 1.64693e-03, 3.68129e-04, -1.2282e-05, -1.4177e-05),
    9: (-4.95017, -2.75856e-02, 2.53634e-03, -2.86738e-04, 2.0877e-05, -1.153e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7688523B2/example-6")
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
