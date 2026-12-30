"""Camera lens, 3 elements, 5.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (19.20642, -0.010243737, -0.009270858, -0.012141643, -0.0047005287, 0.0, 0.0, 0.0),
    6: (0.0, 0.041014658, 0.081738929, -0.31897343, 0.80497156, -0.86008994, 0.30775966, 0.0),
    7: (0.0, 0.064314342, -0.0053249786, 0.037429655, -0.019403391, 0.003905023, 3.341013e-05, 0.0),
    10: (0.0, -0.018420485, 0.0014508599, -0.00017794895, 7.0228893e-06, 2.0077432e-08, 5.6230036e-09, 5.99365e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.05, None),  # 1
    (1.6628, 1.159, 1.53),
    (5.72, 0.153, None),
    (INF, 0.076, None),
    (INF, 0.728, None),  # 5
    (-1.1197, 0.698, 1.583),
    (-1.61415, -0.316, None),
    (INF, 0.401, None),
    (8.13254, 1.765, 1.53),
    (9.83558, 1.273, None),  # 10
    (INF, 0.3, 1.523),
    (INF, 0.025, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7061695B2/example-9")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
