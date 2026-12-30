"""Mirror relay lens, 1:1, for a short projector. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 0.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -1.019789e-06, 1.443295e-10, -7.137023e-15, -3.472316e-18),
    5: (0.0, 4.015744e-07, -2.351044e-11, 3.063089e-14, -4.551714e-18),
    6: (1.59961, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -8.511161e-09, -3.574313e-12, 7.006635e-15, -3.002244e-18),
    8: (1.59961, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.015744e-07, -2.351044e-11, 3.063089e-14, -4.551714e-18),
    10: (0.0, -1.019789e-06, 1.443295e-10, -7.137023e-15, -3.472316e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 3.0, None),  # 1
    (INF, 25.0, 1.5168),
    (INF, 8.82, None),
    (75.20938, 25.0, 1.5094),
    (-86.4008, 62.953784, None),  # 5
    (-107.9892, 9.557316, 1.5094),
    (-135.20655, -9.557316, "mirror"),
    (-107.9892, -62.953784, None),
    (-86.4008, -25.0, 1.5094),
    (75.20938, -2.441341, None),  # 10
    (INF, -30.0, 1.7174),
    (INF, -8.3051, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12769102B2/relay")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["image"] = focus(lens)
print(json.dumps(out))
