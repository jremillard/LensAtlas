"""Rigid endoscope: objective and relay lenses, 27 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.20175, -0.0065172),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2305, 1.769),  # 1
    (INF, 0.1153, None),
    (2.1028, 0.2882, 1.8061),
    (0.4496, 0.2305, None),
    (INF, 0.7927, 1.8061),  # 5
    (INF, 2.2045, 1.8061),
    (-1.2922, 0.1729, None),
    (2.8519, 1.0663, 1.60311),
    (-1.0767, 0.2305, 1.84666),
    (-3.0726, 0.2882, None),  # 10
    (-0.9798, 0.3458, 1.84666),
    (-9.2888, 0.1556, None),
    (2.6974, 0.6282, 1.6516),
    (-2.6974, 2.5533, None),
    (6.883, 14.9914, 1.62004),  # 15
    (INF, 1.4525, None),
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),
    (INF, 14.9914, 1.62004),  # 20
    (-6.883, 2.3055, None),
    (6.883, 14.9914, 1.62004),
    (INF, 1.4525, None),
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),  # 25
    (-9.4871, 0.6801, None),
    (INF, 14.9914, 1.62004),
    (-6.883, 2.3055, None),
    (6.883, 14.9914, 1.62004),
    (INF, 1.4525, None),  # 30
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),
    (INF, 14.9914, 1.62004),
    (-6.883, 2.3055, None),  # 35
    (6.883, 14.9914, 1.62004),
    (INF, 1.4525, None),
    (4.634, 0.928, 1.8061),
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),  # 40
    (INF, 14.9914, 1.62004),
    (-6.883, 2.3055, None),
    (6.883, 14.9914, 1.62004),
    (INF, 1.4525, None),
    (4.634, 0.928, 1.8061),  # 45
    (2.0749, 1.5447, 1.6516),
    (-9.4871, 0.6801, None),
    (INF, 14.415, 1.62004),
    (INF, 0.5764, 1.62004),
    (-18.264, 0.892058, None),  # 50
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-20")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_objective"] = focal_length(build(ROWS[0:14], first=1))
print(json.dumps(out))
