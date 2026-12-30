"""Fourier inspection lens for patterned wafers, folded, with aspheric plate, 10x, 442.5 nm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 1.0  # no value depends on it
DISTANCE = 28.5039  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (0.0, -7.37706e-07, -5.25329e-10, 5.10552e-13, -1.14906e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-30.8674, 4.826, 1.613605),  # 1
    (-38.4006, 2.1198, None),
    (-28.1656, 9.525, 1.715683),
    (-38.8061, 0.5, None),
    (-72.2881, 11.9413, 1.844005),  # 5
    (-55.4938, 0.5, None),
    (-635.9805, 6.985, 1.844005),
    (-103.2759, 0.5, None),
    (88.8919, 7.2182, 1.844005),
    (210.994, 2.8849, None),  # 10
    (INF, 3.0, 1.466149),
    (INF, 67.5, None),
    (INF, 3.0, 1.466149),
    (INF, 0.0, None),
    (INF, 5.0, 1.466149),  # 15
    (INF, 5.0, 1.466149),
    (INF, 0.0, None),
    (INF, 3.0, 1.466149),
    (INF, 34.0, None),
    (INF, 5.0, 1.526025),  # 20
    (INF, 34.3, None),
    (INF, 5.0, 1.746868),
    (INF, 1.5, None),
    (44.764, 5.08, 1.844005),
    (50.2426, 9.2819, None),  # 25
    (-47.1953, 3.81, 1.466149),
    (-80.9227, 123.9232, None),
    (-72.3297, 6.35, 1.844005),
    (-61.963, 311.8775, None),
    (43.6306, 5.08, 1.466149),  # 30
    (49.534, 13.3624, None),
    (-36.1991, 5.08, 1.844005),
    (-42.2545, 275.6579, None),  # 33
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4806774A/tables-3-and-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f1"] = focal_length(build(ROWS[0:10], first=1))
out["f2"] = focal_length(build(ROWS[23:33], first=24))
out["bf"] = focus(lens)
print(json.dumps(out))
