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
    2: (0.0347226, 0.000156933, 0.0, 3.64147e-07, 1.04115e-09, -1.82768e-11, -4.66723e-13, -7.46477e-15, -1.0291e-16, -1.3234e-18),
    3: (-0.0113649, 0.00308014, 0.0, -7.50059e-07, -1.75167e-07, 3.54366e-09, 1.44689e-10, 3.29891e-12, 6.56684e-14, 1.26464e-15),
    8: (-1.14811, 0.00100135, -5.21808e-06, -5.21873e-06, -2.10519e-07, 7.28388e-10, 4.91285e-11, -1.08772e-11, -1.40019e-13, -7.24171e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (25.319, 8.33, 1.60311),  # 1
    (55.604, 3.24, None),
    (-54.142, 1.62, 1.84666),
    (97.828, 3.64, None),
    (73.446, 6.33, 1.62004),  # 5
    (-47.656, 21.79, None),
    (-17.234, 2.59, 1.51633),
    (-28.121, 46.03, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-12")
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
