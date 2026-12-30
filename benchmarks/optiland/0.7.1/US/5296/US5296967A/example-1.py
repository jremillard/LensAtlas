"""Wide angle projection television lens, 77.96 mm F/0.947, example 1. Optiland 0.7.1.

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
DISTANCE = 1013.786  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.0773e-06, -4.8121e-10, 5.9208e-14, 2.1144e-17, 1.4723e-21, -4.3679e-25),
    2: (0.0, -1.0861e-07, 3.735e-10, -6.2577e-13, 8.0409e-16, -4.1164e-19, 7.6817e-23),
    3: (0.0, 1.3182e-06, 6.1627e-11, -1.0535e-13, -4.3847e-17, -1.3007e-20, -3.4893e-24),
    4: (0.0, 1.1142e-06, -4.4386e-10, 6.7432e-14, -3.2528e-17, -2.0555e-20, 2.5439e-24),
    7: (0.0, 1.0338e-06, -2.0472e-10, 4.4943e-14, 1.5481e-16, 7.4959e-20, -5.232e-23),
    8: (0.0, 4.8285e-07, 7.7793e-12, -8.2828e-13, 5.091e-16, 2.1783e-19, -2.9646e-22),
    9: (0.0, -1.8051e-07, -4.0326e-09, 7.9917e-12, -1.079e-14, 7.0376e-18, -1.6617e-21),
    10: (0.0, -9.8972e-08, 1.1325e-09, -4.1976e-12, 6.467e-15, -4.7219e-18, 1.5976e-21),
    11: (0.0, -5.6916e-06, 1.2933e-08, -2.4494e-11, 2.52e-14, -1.3291e-17, 2.6766e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (87.7951, 8.0, 1.49354),  # 1
    (168.2725, 15.09215, None),
    (-157.3325, 9.0, 1.49354),
    (-117.4165, 1.0, None),
    (80.2943, 28.0, 1.64128),  # 5
    (-158.5687, 1.0, None),
    (472.2124, 5.0, 1.49354),
    (124.9835, 7.93515, None),
    (12630.6299, 8.0, 1.49354),
    (-115.8354, 25.07228, None),  # 10
    (-46.2755, 4.0, 1.49354),
    (-45.0, 10.0, 1.433),
    (INF, 13.0, 1.56),
    (-350.0, 0.0, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5296967A/example-1")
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
