"""Wide-angle projection lens for reflective liquid crystal panels, F/2.5, screen at 845 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 845.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -2.77475e-06, -1.25468e-08, 9.31525e-12, 2.79299e-15, -2.80032e-17),
    14: (0.0, -3.07903e-06, -5.12639e-10, -3.36445e-14, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (51.0762, 5.89, 1.7545),  # 1
    (27.772, 10.26, None),
    (56.287, 2.2, 1.7545),
    (23.4777, 28.17, None),
    (55.2196, 4.49, 1.74799),  # 5
    (159.0913, 10.94, None),
    (INF, 30.0, None),
    (75.1512, 12.83, 1.75486),
    (-63.717, 8.32, None),
    (-42.6588, 2.2, 1.80851),  # 10
    (281.4816, 0.1, None),
    (128.9753, 10.4, 1.48749),
    (-70.815, 15.58, None),
    (47.7779, 9.59, 1.493),
    (-1120.8501, 1.17, None),  # 15
    (INF, 41.23, 1.5168),
    (INF, 16.6, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6091550A/example-3-projection-lens")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
