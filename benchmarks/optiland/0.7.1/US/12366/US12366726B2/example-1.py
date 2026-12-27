"""US12366726B2/example-1: wide-angle lens, 19 elements, 14.3 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 22
EPD = 14.3 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.999, 2.0, (1.7725, 49.6)),  # 1
    (19.037, 6.11, None),
    (20.524, 2.0, (1.497, 81.5)),
    (11.924, 14.53, None),
    (-34.204, 1.4, (1.497, 81.5)),  # 5
    (66.841, 6.18, (1.84666, 23.8)),
    (-43.198, 1.54, None),
    (-29.354, 1.2, (1.94594, 18)),
    (-345.384, 2.04, None),
    (76.242, 5.53, (2.001, 29.1)),  # 10
    (-52.136, 1.0, None),
    (-87.065, 1.0, (1.8, 29.8)),
    (39.112, 5.88, (1.53775, 74.7)),
    (-61.329, 0.15, None),
    (140.232, 3.3, (2.001, 29.1)),  # 15
    (-79.219, 3.27, None),
    (-35.786, 1.0, (1.59551, 39.2)),
    (56.288, 1.79, (1.94594, 18)),
    (90.764, 2.39, None),
    (161.169, 3.05, (1.59522, 67.7)),  # 20
    (-88.11, 1.0, None),
    (INF, 6.03, None),  # 22: stop
    (-267.436, 0.8, (1.65412, 39.7)),
    (73.925, 0.15, None),
    (26.821, 10.66, (1.497, 81.5)),  # 25
    (-26.956, 0.9, (1.72047, 34.7)),
    (-95.816, 0.15, None),
    (26.034, 6.33, (1.497, 81.5)),
    (-115.808, 8.7, None),
    (-11385.852, 2.5, (1.854, 40.4)),  # 30
    (53.435, 1.0, None),
    (39.949, 6.77, (1.497, 81.5)),
    (-67.804, 1.2, (1.85478, 24.8)),
    (-148.451, 12.15, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.41374e-05, 2.66951e-08, -7.74059e-11, 1.77746e-14),
    4: (-1.04458, 2.06945e-06, 2.4692e-08, -8.48027e-11, 0.0),
    30: (0.0, -8.19322e-05, 1.55857e-07, 8.01308e-11, -9.41515e-13),
    31: (0.0, -4.83741e-05, 2.39145e-07, -5.32181e-11, -6.89055e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366726B2/example-1")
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
