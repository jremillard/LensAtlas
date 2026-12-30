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

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    6: (0.0, 0.00347895, 0.0, 8.4575e-06, -2.95562e-07, 1.52616e-09, 8.02617e-11, 1.37894e-12, 1.78975e-14, 2.02767e-16),
    8: (0.0, 0.00256464, 0.0, -5.06717e-06, 8.33672e-07, -2.90143e-08, -2.33228e-10, 1.77498e-12, 7.08209e-13, 1.13688e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (24.967, 9.33, 1.6228),  # 1
    (73.358, 3.33, None),
    (-81.702, 2.67, 1.84666),
    (52.896, 3.0, None),
    (51.17, 5.67, 1.5927),  # 5
    (-36.0, 22.2, None),
    (-16.128, 3.33, 1.6968),
    (-20.919, 43.18, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-7")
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
