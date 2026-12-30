"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.34  # no value depends on it
DISTANCE = 618.965  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.648991e-06, 1.655879e-10, 9.524199e-14, -2.780989e-17, -4.53945e-20, 2.788191e-23),
    2: (-1.0, 1.649921e-06, -6.886888e-10, 1.581826e-11, -3.767076e-15, -9.937468e-18, 1.191421e-20),
    3: (-1.0, -5.400523e-06, 4.698744e-09, 6.843361e-13, -6.065264e-15, 2.170843e-17, -3.502293e-20),
    4: (-1.0, 4.376637e-06, -4.418084e-08, 1.30032e-10, -1.313411e-13, 1.437826e-16, -4.881906e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (197.4654, 6.5, 1.491738),  # 1
    (23.6835, 29.2629, None),
    (-74.727, 5.5, 1.491738),
    (17.44, 29.38195, None),
    (124.217, 6.5, 1.833995),  # 5
    (-77.7762, 26.90522, None),
    (INF, 30.0, None),
    (INF, 5.0975, None),
    (INF, 5.2, None),
    (170.9967, 7.5, 1.496998),  # 10
    (-15.5011, 1.2, 1.834803),
    (-211.5709, 0.7, None),
    (81.2858, 7.2, 1.62229),
    (-28.0473, 0.5, None),
    (221.0186, 1.2, 1.7725),  # 15
    (20.8955, 9.5, 1.496998),
    (-62.9428, 0.2, None),
    (24.9626, 7.2, 1.48749),
    (-298.2141, 6.5, None),
    (INF, 16.5, 1.5168),  # 20
    (INF, 5.0, None),
    (INF, 3.0, 1.5094),
    (INF, 0.48302, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-5b")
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
out["magnification"] = magnification(lens)
print(json.dumps(out))
