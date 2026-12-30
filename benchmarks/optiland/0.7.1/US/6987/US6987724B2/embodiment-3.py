"""Blue laser disc lens with a chromatic corrector, 4 elements, 3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (-0.928355, 0.00737867, 0.000515008, 0.00010907, -9.6147e-05, 7.55098e-05, -3.42032e-05, 9.21692e-06, -1.37595e-06, 8.43459e-08),
    6: (-135.791497, 0.00864934, -0.00203022, 0.000375653, -4.31759e-05, -3.37619e-06, -1.23502e-07, 1.42911e-07, 4.33818e-08, -4.10333e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.56452, 1.0, 1.806295),  # 1
    (5.252096, 3.0, 1.605256),
    (-11.863307, 1.0, 1.775916),
    (10.217745, 10.0, None),
    (2.0123, 1.7, 1.623855),  # 5
    (-18.075156, 1.656, None),
    (INF, 0.6, 1.621462),
    (INF, 0.0001892964, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6987724B2/embodiment-3")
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


out = {}
out["f_objective"] = focal_length(build(ROWS[4:6], first=5))
out["first_lens"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
