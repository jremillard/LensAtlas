"""Rigid endoscope, objective and five relay lenses, field 60 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 0.0298, 1.1706e-07, 1.481e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2568, 1.51633),  # 1
    (INF, 0.1712, None),
    (INF, 0.1712, 1.788),
    (1.517, 0.2568, None),
    (INF, 0.6218, 1.788),  # 5
    (INF, 2.2464, 1.788),
    (318.5083, 0.2568, None),
    (2.6974, 1.661, 1.64),
    (-1.4555, 0.4281, 1.84666),
    (-2.1319, 0.0856, None),  # 10
    (5.6192, 0.4281, 1.72825),
    (2.4376, 1.7038, 1.7725),
    (5.8926, 3.4247, None),
    (9.7389, 20.5479, 1.62004),
    (INF, 1.4469, None),  # 15
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),
    (INF, 20.5479, 1.62004),
    (-9.7389, 3.4247, None),  # 20
    (9.7389, 20.5479, 1.62004),
    (INF, 1.4469, None),
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),  # 25
    (INF, 20.5479, 1.62004),
    (-9.7389, 3.4247, None),
    (9.7389, 20.5479, 1.62004),
    (INF, 1.4469, None),
    (13.2329, 2.2688, 1.6516),  # 30
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),
    (INF, 20.5479, 1.62004),
    (-9.7389, 3.4247, None),
    (9.7389, 20.5479, 1.62004),  # 35
    (INF, 1.4469, None),
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),
    (-6.6781, 2.4058, None),
    (INF, 20.5479, 1.62004),  # 40
    (-9.7389, 3.4247, None),
    (9.7389, 20.5479, 1.62004),
    (INF, 1.4469, None),
    (13.2329, 2.2688, 1.6516),
    (-2.9897, 1.1558, 1.8061),  # 45
    (-6.6781, 2.4058, None),
    (INF, 18.5616, 1.62004),
    (INF, 1.8579, 1.51633),
    (-21.6036, 1.705722, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-1")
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


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
