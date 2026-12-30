"""Projection television lens, 100 mm F/1.3, embodiment 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1700.98  # of the object

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00037574, -2.9758e-07, -1.4928e-10, -2.4235e-14, -3.5727e-19, -9.8531e-22, 2.9617e-26, -1.6784e-30),
    5: (0.0, 0.0020962, 5.759e-07, 1.0025e-10, 1.4617e-14, -3.1816e-19, -1.632e-21, -3.6318e-24, 5.1274e-29),
    8: (0.0, -0.017554, 8.5381e-06, -4.7541e-09, -1.4242e-12, 1.8952e-15, 4.5919e-19, -7.0795e-22, 1.4766e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (71.71, 21.7, 1.589),  # 1
    (INF, 0.1, None),
    (71.67, 18.1, 1.491),
    (-131.27, 1.8, 1.592),
    (74.64, 45.7, None),  # 5
    (97.55, 15.8, 1.589),
    (-135.0, 32.4, None),
    (INF, 1.9, 1.491),
    (INF, 3.1, None),
    (INF, 4.2, 1.536),  # 10
    (INF, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4530575A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
