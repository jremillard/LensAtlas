"""Two-element disc objective with a fold mirror, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.405  # um
STOP = 1  # not given in the patent
EPD = 0.03  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.2272049, 25.404755, -322.03916, 2344.2049, -9920.327, 22580.5, -21393.565),
    2: (0.0, -0.7487518066406, 20.59066238403, -278.9924144745, 955.43442294, 9392.33621466, -86225.16816104, 194388.597663),
    3: (0.0, 6.598967097043, -490.422242433, 17960.59105596, -376049.0457697, 4420836.096485, -27414000.00371, 68340921.08378),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.077, 1.28, 1.506),  # 1
    (-2.452, 0.05, None),
    (0.338, 0.342, 1.622),
    (INF, 0.075, None),
    (INF, 0.1, 1.622),  # 5
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7123571B2/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
