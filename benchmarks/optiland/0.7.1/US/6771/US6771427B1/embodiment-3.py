"""Projector lens with a folded path and one curved mirror, 7.9 mm, F/4, throw 0.45 m. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-2.578, -1.0273e-06, -6.6235e-10, -7.2979e-13, -6.8308e-15, 4.2929e-17, -1.0068e-19, 7.3009e-23),
    10: (-0.228, 1.5697e-06, -2.242e-09, 2.3452e-11, -4.6973e-14, 3.5456e-18, 1.772e-19, -2.0286e-22),
    13: (-7.226, 4.5923e-09, -7.5917e-14, 8.6846e-19, -5.1711e-24, -1.66e-30, 1.9636e-34, -7.4399e-40),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (58.19, 11.0, 1.603),  # 1
    (-273.18, 32.3, None),
    (75.74, 9.0, 1.603),
    (-33.9, 1.8, 1.74),
    (228.46, 67.0, None),  # 5
    (1929.73, 6.0, 1.804),
    (-78.35, 18.6, None),
    (53.1, 24.0, 1.60311),
    (34.61, 15.8, None),
    (-22.93, 3.0, 1.60311),  # 10
    (-83.73, 100.0, None),
    (INF, -200.0, "mirror"),
    (-191.8, 450.0, "mirror"),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6771427B1/embodiment-3")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_first"] = focal_length(build(ROWS[0:11], first=1))
out["f"] = None  # this program cannot calculate it
out["f_mirror"] = None  # this program cannot calculate it
out["screen_scale"] = None  # this program cannot calculate it
print(json.dumps(out))
