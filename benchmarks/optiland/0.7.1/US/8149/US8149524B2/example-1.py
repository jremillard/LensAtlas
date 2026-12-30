"""Wide-angle lens, 16 elements, 24.26 mm, f/3.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.660488, 1.6903e-06, 5.21355e-11, 1.39305e-11, -6.83548e-14, -1.94007e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (52.146, 3.8, 1.58313),  # 1
    (13.969, 7.22, None),
    (27.17, 1.8, 1.883),
    (16.83, 8.98, None),
    (-56.224, 1.61, 1.497),  # 5
    (33.389, 1.62, None),
    (42.438, 7.8, 1.61601),
    (-23.155, 1.4, 1.88397),
    (-68.614, 5.35, None),
    (163.816, 8.61, 1.796),  # 10
    (-16.58, 1.48, 1.77236),
    (-49.402, 10.99, None),
    (INF, 0.47, None),
    (22.758, 1.2, 1.78571),
    (15.678, 5.07, 1.67769),  # 15
    (93.75, 0.84, None),
    (66.66, 1.1, 1.883),
    (14.237, 7.73, 1.554),
    (-18.23, 1.0, 1.84175),
    (42.468, 0.49, None),  # 20
    (26.259, 4.67, 1.497),
    (-26.675, 0.15, None),
    (1824.817, 1.2, 1.883),
    (18.568, 7.08, 1.497),
    (-40.152, 0.15, None),  # 25
    (-110.317, 1.79, 1.69895),
    (-51.09, 54.899701, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8149524B2/example-1")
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
