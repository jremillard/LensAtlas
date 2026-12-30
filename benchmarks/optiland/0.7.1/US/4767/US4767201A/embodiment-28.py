"""Camera lens, 5 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    8: (-0.106071, 0.000495645, 0.0, 2.94707e-06, 1.98839e-08, -3.83365e-10, -2.6912e-12, -1.06186e-14, 8.33083e-17, 2.91031e-18),
    9: (-0.416566, 0.000679564, 0.0, 6.75223e-09, -4.41548e-08, -6.63263e-10, -9.01936e-12, -1.01266e-13, 0.0, -9.57618e-18),
    10: (-0.58371, 0.00276906, 0.0, 1.12684e-06, 0.0, -5.81019e-10, 0.0, -8.5802e-13, 0.0, -3.54324e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.645, 8.33, 1.62041),  # 1
    (46.865, 3.23, None),
    (-53.761, 1.67, 1.84666),
    (45.425, 0.81, None),
    (50.615, 6.17, 1.72825),  # 5
    (-49.001, 0.33, None),
    (-1752.554, 2.67, 1.492),
    (-81.43, 21.79, None),
    (-14.538, 2.67, 1.492),
    (-19.752, 47.79, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-28")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
out["bf"] = focus(lens)
print(json.dumps(out))
