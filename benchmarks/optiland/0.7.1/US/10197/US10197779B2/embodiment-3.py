"""US10197779B2/embodiment-3: wide-angle lens, 10 elements, 2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (25.195, 1.2, (1.804, 46.6)),  # 1
    (11.653, 5.0, None),
    (14.557, 0.7, (2.001, 29.1)),
    (6.859, 4.19, None),
    (20.501, 0.5, (1.8061, 40.7)),  # 5
    (5.716, 3.99, None),
    (-73.177, 0.45, (1.59522, 67.7)),
    (9.142, 0.86, None),
    (13.936, 0.45, (2.10205, 16.8)),
    (7.462, 10.57, (2.00069, 25.5)),  # 10
    (-13.962, 4.64, None),
    (INF, 2.56, None),  # 12: stop
    (6.32, 1.94, (1.4971, 81.6)),
    (-17.197, 0.09, None),
    (66.768, 1.39, (1.497, 81.5)),  # 15
    (-5.178, 0.45, (1.84666, 23.8)),
    (16.143, 2.64, None),
    (13.935, 3.54, (1.55332, 71.7)),
    (-5.438, 1.2, None),
    (INF, 1.5, (1.5163, 64.1)),  # 20
    (INF, 2.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (2.00114, -1.01987e-04, -5.728e-06, -7.9018e-08, 2.6292e-09),
    6: (-0.0726641, -3.63561e-04, -2.44288e-05, -2.31468e-07, -2.01264e-09),
    13: (-3.5184, 2.29819e-03, 3.0757e-04, -3.86576e-05, 3.46968e-06),
    14: (4.84763, 1.34834e-03, 2.43191e-04, 0.0, 0.0),
    18: (-3.04798, -6.21861e-04, 2.90573e-05, 1.09122e-06, -4.37169e-08),
    19: (-3.38885, -1.03947e-03, 4.88982e-05, 2.37243e-07, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10197779B2/embodiment-3")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
