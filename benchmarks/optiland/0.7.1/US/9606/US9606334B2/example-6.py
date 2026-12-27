"""US9606334B2/example-6: wide-angle lens, 5 elements, 2.651 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.651 / 2.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (-31.6577, 1.0, (1.5345, 55.7)),  # 1
    (3.4693, 1.3, None),
    (11.355, 1.0, (1.5345, 55.7)),
    (3.3249, 3.58, None),
    (INF, 0.1, None),  # 5: stop
    (4.6849, 2.87, (1.5345, 55.7)),
    (-4.8294, 1.02, None),
    (6.5134, 2.3, (1.5345, 55.7)),
    (-2.8574, 0.18, None),
    (-2.784, 1.0, (1.94595, 18)),  # 10
    (-8.9946, 0.2, None),
    (INF, 0.3, (1.51633, 64.1)),
    (INF, 1.73, None),
    (INF, 0.5, (1.51633, 64.1)),
    (INF, 1.308, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.44682e-04, 3.14019e-08, 8.19535e-13, 1.58276e-17, 2.4435e-22),
    3: (0.0, 8.37611e-04, -1.40781e-07, -4.49003e-12, -8.27799e-17, 0.0),
    4: (0.0, 9.33589e-04, 1.12965e-07, 2.21873e-12, 3.21265e-17, 2.4435e-22),
    6: (0.0, -2.81468e-03, -5.24099e-07, -4.95193e-12, -3.60166e-17, 0.0),
    7: (0.0, 2.8417e-03, 4.50004e-07, 4.79669e-12, 3.81336e-17, 0.0),
    8: (0.0, 3.39812e-03, -1.26824e-07, -1.68209e-13, 9.00907e-18, 0.0),
    9: (0.0, 5.61358e-03, 5.74159e-08, -4.58356e-13, -1.51975e-17, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9606334B2/example-6")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
