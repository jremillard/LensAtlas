"""Wide-angle lens, 11 elements, 1.384 mm, f/1.97092. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.069  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -0.000168213, -2.80339e-05, 6.57944e-07, -5.79998e-09, 0.0),
    4: (-1.01719, 0.00306381, -9.87125e-05, -1.18547e-05, 1.78098e-07, 0.0),
    5: (4.17038, 0.00294363, -0.000586959, 5.39093e-05, -2.26012e-06, 3.46248e-08),
    6: (0.825318, 0.00896634, -0.00104599, 0.000218732, -1.30137e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.6931, 1.5001, 1.91082),  # 1
    (8.8054, 2.1148, None),
    (7.6856, 1.6666, 1.5436),
    (2.097, 4.326, None),
    (-12.9735, 0.8994, 1.5436),  # 5
    (5.5951, 1.4555, None),
    (7.8314, 1.4979, 1.94595),
    (-12.6215, 1.3547, None),
    (INF, 0.5, None),
    (-42.1331, 0.7, 1.94595),  # 10
    (4.4045, 0.01, 1.56732),
    (4.4045, 1.6019, 1.497),
    (-4.156, 0.1997, None),
    (7.4604, 1.9126, 1.497),
    (-13.0726, 0.2, None),  # 15
    (8.2437, 2.1766, 1.59282),
    (-6.4025, 0.01, 1.56732),
    (-6.4025, 0.6994, 1.84666),
    (-14.1779, 1.3, None),
    (INF, 1.25, 1.5168),  # 20
    (INF, 0.641022, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9632290B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
