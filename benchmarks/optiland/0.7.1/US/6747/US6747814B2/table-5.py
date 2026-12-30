"""Camera lens, 5 elements, 5.6 mm, f/2.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-3.96405, -0.00118129, 7.14737e-05, 4.06249e-06, -3.3812e-07),
    10: (10.28667, -0.000729659, 2.49458e-05, 1.16635e-05, -6.47454e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.955, 0.8, 1.697),  # 1
    (3.315, 0.7, None),
    (16.137, 1.8, 1.84666),
    (-7.746, 0.7, None),
    (INF, 1.3, None),  # 5
    (-4.056, 0.8, 1.92286),
    (37.211, 2.7, 1.713),
    (-3.844, 0.3, None),
    (10.819, 2.0, 1.60602),
    (-27.292, 5.049, None),  # 10
    (INF, 2.254, 1.5168),
    (INF, 1.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6747814B2/table-5")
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
out["bf"] = focus(lens)
print(json.dumps(out))
