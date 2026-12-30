"""Wide-angle projection lens f/1.54, 8.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.43  # no value depends on it
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.111658, -7.5343876e-06, 6.3058096e-08, -1.482186e-09, 9.7548956e-12, -3.1755985e-14, 3.1913846e-17),
    2: (-0.3972219, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.00075946205, -1.4937719e-05, 3.8628325e-07, -8.5121653e-09, 1.1157475e-10, -6.0077909e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.39568, 2.654092, 1.53116),  # 1
    (7.792699, 6.0, None),
    (42.97717, 2.665589, 1.64049),
    (13.56337, 3.195455, None),
    (25.75888, 3.0, 1.90679),  # 5
    (-90.84121, 3.488573, 1.72),
    (-44.65395, 2.290683, 1.5588),
    (187.893, 6.298913, None),
    (INF, 1.222442, None),
    (-26.79933, 1.853676, 1.84665),  # 10
    (18.17384, 5.26255, 1.717),
    (-16.63497, 0.05295922, None),
    (171.8864, 4.0, 1.8348),
    (-51.51854, 0.1, None),
    (23.83816, 4.133519, 1.48656),  # 15
    (-56.96615, 1.61142, None),
    (INF, 17.5, 1.5168),
    (INF, 0.08, None),
    (INF, 3.63, 1.4883),
    (-16.86296, 2.0, None),  # 20
    (INF, 0.7, 1.51633),
    (INF, 0.0, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8587873B2/example-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
