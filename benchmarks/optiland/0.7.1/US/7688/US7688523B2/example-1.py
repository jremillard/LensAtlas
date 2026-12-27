"""US7688523B2/example-1: miniature camera lens, 4 elements, 5.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.784, 1.14, (1.5318, 56)),
    (-2.998, 0.08, None),
    (-7.95, 0.43, (1.583, 30)),
    (2.776, 1.26, None),  # 5
    (3.909, 0.74, (1.583, 30)),
    (3.506, 0.66, None),
    (1.639, 0.88, (1.5318, 56)),
    (1.561, 1.0, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.418177, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.608738, -1.78366e-02, -5.79114e-03, -4.77552e-03, 0.0, 0.0),
    3: (-8.01419, -2.48068e-02, 5.6121e-03, -5.72821e-03, 0.0, 0.0),
    4: (3.05973, -6.31504e-03, 3.60684e-02, -1.42816e-02, 1.91511e-03, 0.0),
    5: (1.59232, -3.85594e-02, 3.57031e-02, -1.37702e-02, 3.64593e-03, -8.08998e-04),
    6: (-3.84979, -6.79636e-03, 1.29538e-03, -9.04145e-04, 1.15304e-04, -2.404e-06),
    7: (-30.0, 4.68503e-03, -1.16936e-03, -3.829e-04, 7.1042e-05, -3.561e-06),
    8: (-4.64748, -2.54381e-02, 1.89062e-03, 2.7271e-05, -3.963e-06, -5.6e-08),
    9: (-4.31928, -1.93208e-02, 1.746e-03, -1.64924e-04, 1.4114e-05, -4.7e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7688523B2/example-1")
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
