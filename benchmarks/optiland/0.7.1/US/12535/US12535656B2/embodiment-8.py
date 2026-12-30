"""Infrared projection lens of three plastic lenses, f/2.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.064  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.882, 0.094076, -44.931, 884.43, -11009.0, 72510.0, -190950.0),
    3: (0.63574, 0.39398, -3.3618, 33.334, -167.67, 224.46, 897.64),
    4: (-0.63032, -1.1936, -7.2354, 72.604, -490.93, 1624.1, -1784.8),
    5: (-0.79835, -0.23674, -1.2366, 8.7894, -31.535, 48.237, -25.17),
    6: (12.824, 0.3389, -0.29319, 0.045279, 0.23967, -0.20516, 0.045873),
    7: (-29.15, -0.2734, 0.91826, -1.5009, 1.5116, -0.78095, 0.14602),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (-1.544, 0.447, 1.6186),
    (-0.681, 0.478, None),
    (-0.519, 0.401, 1.6186),
    (-0.649, 0.035, None),  # 5
    (6.028, 0.794, 1.6186),
    (-1.953, 0.743, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12535656B2/embodiment-8")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
