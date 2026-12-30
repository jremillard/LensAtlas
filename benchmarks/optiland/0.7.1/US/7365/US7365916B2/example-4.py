"""Wide-angle lens, 17 elements, 9.6 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.5636, 8.0712e-06, -2.4905e-08, -1.7954e-10, 2.6353e-13),
    5: (-1.5636, 8.0712e-06, -2.4905e-08, -1.7954e-10, 2.6353e-13),
    8: (-3.4604, -5.188e-05, -8.9014e-08, -3.1396e-13, -2.5652e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (46.0209, 3.0, 1.83481),  # 1
    (29.8742, 6.55, None),
    (33.4123, 2.47, 1.883),
    (13.786, 0.03, 1.4645),
    (13.786, 8.5, None),  # 5
    (83.4384, 2.0, 1.603),
    (21.3241, 4.1, None),
    (31.4137, 0.5, 1.55389),
    (76.9429, 1.8, 1.7725),
    (17.7035, 6.91, None),  # 10
    (17.2603, 1.8, 1.83481),
    (11.1396, 9.47, 1.6398),
    (-69.6428, 2.05, None),
    (-1066.2089, 1.31, 1.83481),
    (9.7677, 4.79, 1.6398),  # 15
    (-83.7543, 2.5, None),
    (INF, 2.5, None),
    (450.6969, 3.79, 1.57501),
    (-11.7053, 2.0, 1.83481),
    (46.2041, 0.1, None),  # 20
    (32.1479, 3.76, 1.5168),
    (-15.2302, 3.5, None),
    (-54.419, 0.8, 1.83481),
    (28.7972, 5.16, 1.49782),
    (-22.8428, 0.1, None),  # 25
    (47.663, 7.0, 1.49782),
    (-14.7956, 1.0, 1.834),
    (-21.525, 39.62, None),  # 28
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7365916B2/example-4")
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
