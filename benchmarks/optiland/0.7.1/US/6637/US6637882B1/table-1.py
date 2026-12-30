"""Eye viewing device for the retina, illumination system. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it
DISTANCE = 4.656  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.224406, 0.0, 0.0, 0.0, 0.0),
    6: (-2.037497, 0.0, 0.0, 0.0, 0.0),
    11: (-2.42796, -0.000246, 5.3906e-07, 5.1989e-09, -2.8038e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 1.0, 1.523),  # 1
    (INF, 6.12, None),
    (INF, 1.0, 1.523),
    (INF, 4.8, None),
    (10.213177, 6.0, 1.4917),  # 5
    (-11.362687, 24.63, None),
    (INF, 0.28, 1.5),
    (INF, 12.62, None),
    (INF, 46.6, None),
    (-46.5, 9.5, 1.4917),  # 10
    (-8.509, 26.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6637882B1/table-1")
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
