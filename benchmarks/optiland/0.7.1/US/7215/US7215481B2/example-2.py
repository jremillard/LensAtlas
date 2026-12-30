"""Camera lens, 11 elements, 12.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.4515, -4.6778e-05, -3.461e-07, -2.6741e-09),
    17: (0.0, 2.9864e-05, 8.1338e-09, 1.9789e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (34.7869, 2.0, 1.7725),  # 1
    (16.2237, 7.1717, None),
    (41.7532, 3.5469, 1.80518),
    (103.0721, 0.15, None),
    (25.9065, 2.0, 1.48749),  # 5
    (10.6696, 17.05685, None),
    (95.4643, 4.5445, 1.57501),
    (-10.1692, 2.0, 1.7725),
    (193.6844, 0.1, None),
    (42.5027, 2.6873, 1.80518),  # 10
    (-128.1902, 4.5268, None),
    (INF, 6.11814, None),
    (-35.0299, 2.0, 1.80518),
    (27.1767, 4.7099, 1.58913),
    (-38.0739, 0.15, None),  # 15
    (47.8802, 4.1653, 1.58913),
    (-36.6897, 0.15, None),
    (-68.0376, 2.0, 1.80518),
    (-172.149, 4.2606, 1.7725),
    (-24.2548, 30.0, None),  # 20
    (INF, 4.2, 1.51633),
    (INF, 2.5069, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7215481B2/example-2")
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
