"""Lens that images the reticle masking blades, 4.73 times larger, 248 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.24833  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 49.615  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.1151204, 3.6489383e-08, 1.6169445e-12, -7.0228033e-17, 3.6695356e-21, 0.0),
    8: (-0.01464591, 3.706003e-08, 9.257726e-13, -1.0037407e-17, 2.9843433e-21, 0.0),
    13: (3.903e-05, -1.3705523e-09, -9.0824867e-13, 8.1297785e-17, -5.6418498e-21, 0.0),
    19: (-0.00015001, 1.7085177e-08, 1.837306e-11, -4.9871601e-15, 6.1193181e-19, -2.3186913e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-36.076, 39.343, 1.50839),  # 1
    (-58.772, 7.28, None),
    (769.933, 46.491, 1.50839),
    (-154.827, 24.882, None),
    (251.853, 42.379, 1.50839),  # 5
    (-5038.206, 177.092, None),
    (1206.092, 26.134, 1.50839),
    (-382.601, 2.521, None),
    (INF, 16.0, None),
    (INF, 48.808, None),  # 10
    (220.678, 54.515, 1.50839),
    (-329.344, 23.787, None),
    (-2544.603, 12.265, 1.50839),
    (107.244, 178.887, None),
    (INF, 312.788, None),  # 15
    (-634.092, 24.232, 1.50839),
    (-177.052, 24.158, None),
    (-1168.238, 15.641, 1.50839),
    (-3520.69, 9.182, None),
    (INF, 4.0, 1.50839),  # 20
    (INF, 60.0, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6366410B1/table-2")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
