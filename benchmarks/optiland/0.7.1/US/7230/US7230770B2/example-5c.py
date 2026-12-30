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
EPD = 0.35  # no value depends on it
DISTANCE = 614.188  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.528519e-06, 3.448567e-12, -4.292583e-14, -3.619658e-17, -1.701987e-20, 1.314269e-23),
    2: (-1.0, 2.109818e-06, 3.023642e-09, 9.492966e-12, -1.157716e-15, -3.565703e-18, 4.268935e-21),
    3: (-1.0, -2.425213e-06, 5.080445e-09, 2.418222e-12, -6.174929e-15, -2.645332e-18, -5.539453e-21),
    4: (-1.0, 2.375087e-06, -2.036229e-08, 7.245023e-11, -9.508187e-14, -3.796912e-17, 1.020897e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (359.6287, 6.5, 1.491738),  # 1
    (22.9087, 33.97886, None),
    (-77.597, 6.5, 1.491738),
    (26.5091, 28.88589, None),
    (259.5916, 9.0, 1.833995),  # 5
    (-69.761, 1.0, None),
    (INF, 82.7815, None),
    (INF, 10.49429, None),
    (-126.309, 4.0, 1.48749),
    (-17.7188, 1.2, 1.833995),  # 10
    (-141.5408, 1.0, None),
    (327.7284, 3.5, 1.62229),
    (-30.9934, 10.14421, None),
    (55.8765, 1.2, 1.7725),
    (26.8653, 5.5, 1.48749),  # 15
    (-75.5073, 0.2, None),
    (31.6739, 4.5, 1.48749),
    (-209.7605, 4.24, None),
    (INF, 25.0, 1.60738),
    (INF, 4.24, None),  # 20
    (INF, 3.0, 1.52249),
    (INF, 0.0, None),
    (INF, 3.0, 1.5094),
    (INF, 0.00011, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-5c")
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
