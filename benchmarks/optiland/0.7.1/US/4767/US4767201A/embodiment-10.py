"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    5: (0.0, -0.000254556, -1.39147e-06, 1.17392e-11, 7.41638e-15, 7.47286e-19),
    6: (0.0, -0.000107394, 5.94152e-07, 1.8555e-10, 1.85067e-14, 1.9244e-18),
    8: (0.0, 0.00276633, 2.21084e-06, -1.942e-09, -1.18246e-12, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.574, 6.47, 1.56883),  # 1
    (97.945, 3.23, None),
    (-73.212, 1.62, 1.80518),
    (80.62, 6.1, None),
    (76.396, 3.87, 1.60717),  # 5
    (-50.391, 20.52, None),
    (-17.153, 2.5, 1.63854),
    (-23.722, 48.3, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-10")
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
out["bf"] = focus(lens)
print(json.dumps(out))
