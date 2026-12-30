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
    5: (0.0, 4.94611e-05, 0.0, -4.87911e-06, 1.71412e-08, 4.46202e-10, 4.61797e-12, 3.48215e-14, 1.86574e-16, 2.30924e-19),
    9: (0.0, 0.00235661, 0.0, -3.60474e-06, 7.93398e-07, -3.28026e-08, -2.2999e-10, 6.11902e-12, 8.99651e-13, 1.70282e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.422, 9.33, 1.6228),  # 1
    (70.625, 3.33, None),
    (-93.604, 2.67, 1.84666),
    (46.465, 3.0, None),
    (56.339, 4.5, 1.5927),  # 5
    (-31.977, 1.17, 1.7495),
    (-42.929, 18.95, None),
    (-15.685, 3.33, 1.6968),
    (-20.13, 46.41, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-8")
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
