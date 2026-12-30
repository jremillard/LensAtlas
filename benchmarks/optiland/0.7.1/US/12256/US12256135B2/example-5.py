"""Camera lens, 7 elements, 10.39 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    9: (0.0, 0.0102926, -0.0223331, 0.021097, -0.0137107, 0.00433469, -0.000499539, 0.0, 0.0),
    10: (0.0, 0.0101369, -0.0134981, 0.0134718, -0.00817785, 0.00244157, -0.000249052, 0.0, 0.0),
    11: (-34.4235, 0.00036509, -0.0131612, 0.0147395, -0.00661143, 0.00144729, -0.000137858, 0.0, 6.72689e-07),
    12: (-3.08794, 0.0454234, -0.0469366, 0.0271741, -0.00952789, 0.00188545, -0.000171551, 0.0, 7.65261e-07),
    13: (-47.2297, 0.0557242, -0.0362984, 0.0128857, -0.00340402, 0.000648527, -8.43606e-05, 6.89276e-06, -2.63594e-07),
    14: (-19.8741, 0.0169037, -0.0210859, 0.0131038, -0.00543361, 0.0013877, -0.000211629, 1.7676e-05, -6.17168e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-11.704, 0.29, 1.5927),  # 1
    (4.905, 0.08, None),
    (5.13, 1.22, 1.91082),
    (-29.778, 0.32, None),
    (INF, 0.92, None),  # 5
    (5.703, 1.26, 1.8707),
    (-8.099, 0.18, 1.76182),
    (5.381, 0.68, None),
    (-21.874, 0.63, 1.535),
    (-135.199, 1.97, None),  # 10
    (-5.817, 1.59, 1.535),
    (-5.05, 0.18, None),
    (6.415, 1.77, 1.535),
    (8.812, 4.558337, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12256135B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
