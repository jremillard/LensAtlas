"""Blue-laser disc optics with doublet coupling lens, NA 0.85, example 15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 4
EPD = 0.41  # no value depends on it
DISTANCE = 6.536  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.00116889, -0.000226521, -1.51997e-05, -9.99215e-06, 0.0, 0.0, 0.0),
    4: (-0.110336, -0.00606085, -0.00128275, -0.000542297, -0.000100527, 0.0, 1.39738e-08, -8.24879e-06),
    5: (105.4694, 0.00729587, -0.00189725, 0.000480216, -0.00210959, 0.000607924, 0.0, 0.0),
    6: (-0.193622, 0.0188729, -0.0173007, 0.114561, -0.1429, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (14.551, 1.0, 1.91409),  # 1
    (2.387, 2.1, 1.71548),
    (-5.102, 6.464, None),
    (1.87, 1.7, 1.52491),
    (21.104, 0.6, None),  # 5
    (0.916, 1.1, 1.52491),
    (INF, 0.15, None),
    (INF, 0.1, 1.6195),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6876501B2/example-15")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_obj"] = focal_length(build(ROWS[3:7], first=4))
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
