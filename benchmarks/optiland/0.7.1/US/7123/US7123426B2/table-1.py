"""Very wide-angle projection lens, 11 lenses, f = 8.8 mm, F/3, half field 55 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.55  # um
STOP = 8
EPD = 0.44  # no value depends on it
DISTANCE = 755.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.8938386, 1.99e-05, -7.468e-08, 3.523e-10, -5.97e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (69.7004, 3.0, 1.62261),  # 1
    (25.176, 0.05, None),
    (25.176, 4.0, 1.49296),
    (11.09472, 35.68789, None),
    (74.447, 1.866667, 1.77582),  # 5
    (9.0968, 7.2, 1.62366),
    (-12.5675, 2.0, 1.77582),
    (-46.676, 6.775973, None),
    (-80.8308, 2.333333, 1.71583),
    (85.79379, 1.491645, None),  # 10
    (-67.755, 5.352434, 1.4983),
    (-18.0787, 0.1866667, None),
    (56.217, 9.481976, 1.4983),
    (-27.3991, 0.1866667, None),
    (91.167, 2.4, 1.81185),  # 15
    (20.5695, 11.47223, 1.4983),
    (-115.465, 0.1866667, None),
    (32.0, 5.992456, 1.4983),
    (231.217, 2.692432, None),
    (INF, 23.4, 1.51852),  # 20
    (INF, 1.0, None),
    (INF, 3.0, 1.48897),
    (INF, 0.48, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123426B2/table-1")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
lens = build(ROWS)
out["bfl"] = focus(lens)
print(json.dumps(out))
