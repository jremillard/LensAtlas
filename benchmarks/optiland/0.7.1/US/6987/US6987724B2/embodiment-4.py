"""Blue laser disc lens with a chromatic corrector, 3 elements, 1.7824 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.089  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.697423, 0.0121877, 0.00186663, 0.000411872, -0.000145635, 6.58968e-05, 2.2426e-05, 5.60839e-06, 3.078e-06, -2.33787e-06),
    5: (-27.25819, 0.359235, 0.0784442, -1.72135, 1.96996, -1.11915e-10, -9.13659e-12, -7.35287e-13, -1.75404e-14, 6.3683e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1114.8292, 1.0, 1.741876),  # 1
    (2.57236, 3.0, 1.742841),
    (-2735.69376, 10.0, None),
    (1.41052, 2.75, 1.715566),
    (-2.48758, 0.271251, None),  # 5
    (INF, 0.1, 1.621462),
    (INF, 9.24131e-05, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6987724B2/embodiment-4")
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
out["f_objective"] = focal_length(build(ROWS[3:5], first=4))
out["first_lens"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
