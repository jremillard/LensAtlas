"""Lithography lens with a beam splitter and a concave mirror for 157 nm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.15763  # um
STOP = 28
EPD = 1.0  # no value depends on it
DISTANCE = 75.023  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, 1.58e-08, 6.7e-13, 2.3e-17, 1.07e-22, -7.06e-27, 0.0, 0.0, 0.0),
    17: (0.0, -2.95e-08, -1.03e-12, 3.89e-17, -1.19e-21, 2.4e-24, -7.2e-29, 0.0, 0.0),
    19: (0.0, 1.39e-07, 4.23e-12, 1.09e-16, -1.59e-20, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 4.78e-08, 4.96e-12, 3.33e-16, 0.0, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 4.62e-08, 5.21e-13, 2.76e-16, -1.12e-19, 3.26e-23, -5.38e-27, 4.85e-31, -1.79e-35),
    40: (0.0, 2e-07, 7.54e-12, -1.6e-15, 6.1e-20, 1.08e-23, 0.0, 0.0, 0.0),
    42: (0.0, -3.82e-07, 3.51e-10, -9.86e-14, -9.85e-16, 1.57e-18, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-147.1623, 15.984, 1.55841),  # 1
    (-180.9092, 0.7, None),
    (-195.2149, 16.044, 1.55841),
    (429.6174, 25.915, None),
    (1041.8189, 32.79, 1.55841),  # 5
    (-323.4463, 1.842, None),
    (1391.461, 40.0, 1.55841),
    (-434.9808, 0.7, None),
    (-867.3896, 23.643, 1.55841),
    (-340.2224, 96.83, None),  # 10
    (INF, -96.83, "mirror"),
    (-284.7532, -39.085, 1.55841),
    (2733.3227, -0.7, None),
    (-251.834, -37.88, 1.55841),
    (-1890.6267, -37.107, None),  # 15
    (1652.3835, -15.0, 1.55841),
    (-123.2342, -34.072, None),
    (7167.3148, -26.162, 1.55841),
    (-161.5294, -16.98, None),
    (-7689.1844, -15.0, 1.55841),  # 20
    (-364.447, -10.232, None),
    (INF, -239.911, 1.55841),
    (INF, -19.521, None),
    (436.4421, 19.521, "mirror"),
    (INF, 119.955, 1.55841),  # 25
    (INF, -119.955, "mirror"),
    (INF, -2.5, None),
    (INF, -7.32, None),
    (-11835.2915, -21.153, 1.55841),
    (-22182.225, -0.7, None),  # 30
    (-395.2489, -20.0, 1.55841),
    (-1962.5819, -10.468, None),
    (-299.9226, -27.263, 1.55841),
    (-25197.9401, -0.752, None),
    (-321.0548, -22.837, 1.55841),  # 35
    (-144.5063, -5.603, None),
    (-178.0837, -22.597, 1.55841),
    (338.4456, -0.7, None),
    (-96.0589, -23.237, 1.55841),
    (-141.1939, -0.871, None),  # 40
    (-94.5774, -51.253, 1.55841),
    (-970.0583, -4.18, None),  # 42
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6765729B2/embodiment-5")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
