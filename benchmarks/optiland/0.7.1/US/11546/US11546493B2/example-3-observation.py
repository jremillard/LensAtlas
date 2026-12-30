"""Viewfinder of the reversed Galilean type, angular magnification 0.508. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11
    1: (2.4685, 0.4089),
    2: (1.4061, 1.4713),
    3: (0.3438, 2.5336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 0.00045639921, -6.9757365e-06, 4.7475882e-08, -1.1088672e-10),
    13: (0.0, 0.00048784631, -6.3970454e-06, 3.193077e-08, 5.52303e-11),
}  # fmt: skip


def rows(d9, d11):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-91.4527, 1.0, 1.5168),  # 1
        (16.2415, 2.1653, None),
        (-9394.8803, 0.7, 1.741),
        (36.0206, 0.9365, None),
        (INF, 7.6344, 1.70155),  # 5
        (INF, 7.6344, 1.70155),
        (INF, 0.0187, None),
        (-228581.908, 0.5989, 1.89286),
        (29.7673, d9, None),
        (22.724, 3.8345, 1.95375),  # 10
        (-34.4243, d11, None),
        (-29.4205, 0.6153, 1.63351),
        (-64.505, 0.3048, None),
        (INF, 1.0, 1.5168),
        (INF, 17.5, None),  # 15
        (INF, 0.0, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11546493B2/example-3-observation")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["dioptre_1"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["dioptre_2"] = 1000 / focus(lens)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["dioptre_3"] = 1000 / focus(lens)
print(json.dumps(out))
