"""Hand-held lens for looking into the eye with a slit lamp, 90 dioptres, aspheric on both sides. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    2: (-2.1025, -0.000131307, -1.53653e-05, 5.047e-06, -4.42296e-07, 1.87113e-08, -3.33355e-10),
    3: (-2.1025, 0.000131307, 1.53653e-05, -5.047e-06, 4.42296e-07, -1.87113e-08, 3.33355e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 9.68, None),  # 1
    (11.6, 7.71, 1.523),
    (-11.6, 9.68, None),  # 3
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4627694A/example-90-dioptres")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
