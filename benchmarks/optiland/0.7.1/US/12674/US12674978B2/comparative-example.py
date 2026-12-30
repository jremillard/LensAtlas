"""Headset eyepiece, 2 elements, 15.908 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.8  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.83587e-06, -5.07475e-09, -1.36718e-10, 0.0),
    3: (0.0, 1.18732e-05, -1.1717e-08, 0.0, 0.0),
    5: (-0.955407, 9.08921e-08, 5.01351e-09, -2.17939e-11, 2.09274e-14),
    7: (0.0, 1.18732e-05, -1.1717e-08, 0.0, 0.0),
    9: (-0.955407, 9.08921e-08, 5.01351e-09, -2.17939e-11, 2.09274e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.0, None),  # 1
    (414.2717, 2.635, 1.6355),
    (-111.1267, 1.912, None),
    (INF, 6.5, 1.5439),
    (-46.6652, -6.5, "mirror"),  # 5
    (INF, -1.912, None),
    (-111.1267, 1.912, "mirror"),
    (INF, 6.5, 1.5439),
    (-46.6652, 1.545, None),
    (INF, 0.281, 1.4917),  # 10
    (INF, 0.7, 1.5168),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12674978B2/comparative-example")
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


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
