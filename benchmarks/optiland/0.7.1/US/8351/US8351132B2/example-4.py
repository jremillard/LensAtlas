"""Miniature camera lens, 5 elements. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.905, 0.00132337, -0.000557899, -0.00143473, -0.00222137, 0.0, 0.0),
    3: (1.862, -0.0109219, -0.00804554, -0.00235317, -0.00118504, 0.0, 0.0),
    4: (0.002, -0.00366422, -0.0020123, -0.000531835, 0.000479498, 0.0, 0.0),
    5: (4.335, 0.00270899, -0.00113574, -0.00049026, 0.00180836, -0.000162478, 0.0),
    6: (10.316, -0.00727178, -0.000391332, 0.00154472, -0.00116789, 0.0, 0.0),
    7: (-0.141, 0.00142977, -0.0027727, -0.000635765, 3.1147e-05, 0.0, 0.0),
    8: (-2.148, -0.000289521, -0.00732016, 0.00230191, -0.00022467, 0.0, 0.0),
    9: (0.0, -0.0071269, -0.000353107, 0.000355327, -2.23638e-05, 0.0, 0.0),
    10: (-12.054, -0.0227895, 0.00294208, -0.000426294, 2.18443e-05, -9.57743e-09, -1.59351e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.15, None),  # 1
    (2.315, 1.2, 1.53367),
    (-6.27, 0.08, None),
    (-58.293, 0.35, 1.6142),
    (3.746, 0.81, None),  # 5
    (-4.73, 0.61, 1.617),
    (-5.093, 0.66, 1.524),
    (-1.596, 0.67, None),
    (-4.354, 0.5, 1.53367),
    (2.797, 0.82, None),  # 10
    (INF, 0.3, 1.51633),
    (INF, 0.34, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8351132B2/example-4")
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
