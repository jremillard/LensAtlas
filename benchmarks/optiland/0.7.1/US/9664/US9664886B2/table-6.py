"""Tube lens with aspheres, 7 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (-2.0, 0.000227, 1.64e-06, 1.2e-09, 1.02e-12),
    2: (-0.0716, 7.2e-05, 1.75e-06, 1.41e-09, 1.29e-12),
    9: (-0.1061, 0.000332, 3.98e-06, -6.42e-09, 4.6e-12),
    10: (0.0, -0.00039518, 3.36e-06, -7.13e-09, 4.42e-12),
    11: (0.0, -9.02e-05, 4.16e-08, 1.62e-09, -1.27e-12),
    12: (0.0, 7.75e-05, 1.17e-07, 3.29e-09, -2.4e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (102.094, 8.64, 1.497),  # 1
    (430.3744, 2.5322, None),
    (40.6782, 14.02, 1.497),
    (-1456.2435, 5.9978, 1.51633),
    (31.4159, 19.7771, None),  # 5
    (-71.3563, 8.012, 1.72047),
    (-352.2736, 7.8017, 1.43875),
    (-73.5208, 14.6525, None),
    (-802.0276, 5.8765, 1.43875),
    (-159.9876, 0.2926, None),  # 10
    (102.985, 16.3333, 1.834),
    (167.4128, 111.8960111, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9664886B2/table-6")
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
