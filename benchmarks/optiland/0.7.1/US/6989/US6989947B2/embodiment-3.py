"""Camera lens, 3 elements, 1 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.434, -0.487, 9.42, -56.6, 1020.0),
    2: (9.98, 2.56, -41.9, 3799.0, 234200.0),
    4: (0.398, 5.362, -721.0, 82900.0, -2470000.0),
    5: (-0.2502, 7.99, 13.19, 67.34, 2543.0),
    6: (26.64, -0.004317, 2.109, 11.9, -41.0),
    7: (-63.1, -4.17, 17.55, -44.6, 140.1),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.353, 0.299, 1.525),  # 1
    (0.611, 0.0263, None),
    (INF, 0.0646, None),
    (-0.302, 0.278, 1.525),
    (-0.268, 0.0421, None),  # 5
    (2.763, 0.2106, 1.525),
    (1.127, 0.2703, None),
    (INF, 0.125, 1.5),
    (INF, 0.1, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6989947B2/embodiment-3")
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
out["f_L1"] = None  # this program cannot calculate it
out["f_L2"] = None  # this program cannot calculate it
out["f_L3"] = None  # this program cannot calculate it
print(json.dumps(out))
