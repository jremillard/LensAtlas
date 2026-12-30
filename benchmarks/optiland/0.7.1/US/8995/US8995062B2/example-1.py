"""Compact projection lens f/1.58, 21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 933.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (7.414647, 6.7935284e-07, -8.2337152e-07, 1.9695232e-08, -2.9281562e-10, 2.1699396e-12, -6.9322994e-15),
    12: (0.0, 4.3682923e-05, -5.4593537e-07, 1.5209052e-08, -2.1390045e-10, 1.6428553e-12, -5.1973996e-15),
    16: (-431.4725, -0.00099371387, 6.1908039e-05, -2.0665653e-06, 3.9019349e-08, -3.8642184e-10, 1.5582046e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (15.48539, 5.23, 1.8348),  # 1
    (83.58183, 0.79, None),
    (71.37804, 1.47, 1.48749),
    (7.748367, 6.3, None),
    (INF, 2.2, None),  # 5
    (-9.242815, 1.21, 1.84665),
    (20.02491, 5.97, 1.8348),
    (-16.7116, 0.53, None),
    (126.4536, 5.45, 1.8348),
    (-23.38616, 0.349776, None),  # 10
    (33.55407, 6.57, 1.53116),
    (-345.65, 2.215, None),
    (INF, 17.5, 1.5168),
    (INF, 0.08, None),
    (INF, 3.63, 1.5445),  # 15
    (-24.38642, 2.0, None),
    (INF, 0.7013211, 1.51633),
    (INF, 0.0, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8995062B2/example-1")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
