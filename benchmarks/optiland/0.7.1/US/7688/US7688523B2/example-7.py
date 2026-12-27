"""US7688523B2/example-7: miniature camera lens, 4 elements, 5.817 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.817 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.43, 0.84, (1.5318, 56)),
    (-6.047, 0.05, None),
    (6.279, 0.4, (1.583, 30)),
    (1.802, 1.63, None),  # 5
    (4.781, 0.92, (1.583, 30)),
    (3.087, 0.47, None),
    (1.824, 1.14, (1.5318, 56)),
    (2.204, 1.0, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.25, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.403625, -1.32522e-02, -2.48146e-03, -6.85541e-03, 0.0, 0.0),
    3: (-29.6314, -1.65891e-02, 1.08492e-03, -6.18565e-03, 0.0, 0.0),
    4: (-30.0, -3.25199e-02, 3.13563e-02, -1.03164e-02, 1.29181e-03, 0.0),
    5: (0.48805, -7.98554e-02, 3.82313e-02, -1.64131e-02, 4.56374e-03, -2.22199e-03),
    6: (-1.57571, -7.84038e-03, 1.44951e-03, -7.68916e-04, 1.06609e-04, -4.15e-06),
    7: (-22.8808, 9.61994e-04, 8.06526e-04, -5.22517e-04, 6.9079e-05, -3.04e-06),
    8: (-5.32726, -1.54789e-02, 1.17813e-03, 2.3521e-05, -4.029e-06, 1.03e-07),
    9: (-4.50315, -1.58654e-02, 1.63631e-03, -2.04459e-04, 1.563e-05, -3.68e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7688523B2/example-7")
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
