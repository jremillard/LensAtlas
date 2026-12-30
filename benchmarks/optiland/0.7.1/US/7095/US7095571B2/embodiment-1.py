"""Small camera lens, 3 elements, with the infrared filter between lens 2 and lens 3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (9.289409, -0.0929926, -0.0213666, 0.00576697, -0.0951434),
    5: (0.220806, -0.00267368, -0.0283598, 0.0312522, -0.0160052),
    8: (10.0, -0.108744, 0.00388674, 0.0124078, -0.0032684),
    9: (-5.124037, -0.0605616, 0.0102495, 6.97619e-05, -0.000243352),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.11, None),  # 1
    (1.88799, 0.8, 1.4874),
    (7.41497, 0.54, None),
    (-5.73095, 1.1, 1.5247),
    (-1.62199, 0.1, None),  # 5
    (INF, 0.3, 1.5168),
    (INF, 0.69, None),
    (-4.56488, 0.76, 1.607),
    (2.38436, 0.66, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7095571B2/embodiment-1")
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
out["image_distance"] = focus(lens)
print(json.dumps(out))
