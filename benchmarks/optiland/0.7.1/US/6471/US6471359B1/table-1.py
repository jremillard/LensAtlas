"""Wide projection lens for a flat television, 11.499 mm, field 80 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.58  # no value depends on it
DISTANCE = 540.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2.218449, 9.3441e-07, 1.25542e-09, -9.54133e-13, 2.1207e-16),
    2: (0.053179, -8.4925e-07, 3.63847e-09, -2.16156e-12, -2.96822e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (78.70784, 5.0, 1.492),  # 1
    (37.29446, 23.7, None),
    (125.68927, 5.0, 1.755199),
    (31.48412, 12.421938, None),
    (-160.0, 5.0, 1.563839),  # 5
    (160.0, 6.519286, None),
    (-61.01801, 13.0, 1.60342),
    (-29.34008, 4.0, 1.744002),
    (-63.37559, 11.0, None),
    (364.63158, 12.384505, 1.60342),  # 10
    (-98.4377, 129.631359, None),
    (INF, 19.1, None),
    (850.0, 3.0, 1.716998),
    (23.92095, 10.0, 1.755199),
    (-179.78647, 8.8, None),  # 15
    (126.51535, 13.0, 1.487489),
    (-28.07726, 2.2, 1.755198),
    (42.15786, 11.0, 1.487489),
    (-73.89607, 1.0, None),
    (71.45247, 11.0, 1.60311),  # 20
    (-61.40521, 15.0, None),
    (INF, 1.0, 1.516798),
    (INF, 1.5, None),
    (INF, 28.8, 1.647689),
    (INF, 25.9, 1.846662),  # 25
    (INF, 0.7, 1.516798),
    (INF, 5.0, None),
    (INF, 1.1, 1.516798),
    (INF, 0.0, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6471359B1/table-1")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
