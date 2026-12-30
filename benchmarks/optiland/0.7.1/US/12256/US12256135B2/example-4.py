"""Camera lens, 7 elements, 12.94 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -0.00803294, 0.000642603, -1.71864e-05, -2.1821e-05, 5.95829e-06, -3.26994e-07),
    8: (0.0, -0.00937478, 0.000554245, -6.6946e-05, -6.99311e-06, 1.91513e-06, -4.3153e-08),
    11: (0.0, 0.00204929, 0.000243258, -7.52984e-05, 7.10962e-06, -4.53349e-07, 1.70146e-08),
    12: (0.0, 0.00256257, 0.000207946, -4.35551e-05, 3.28693e-06, -1.10371e-07, 1.45867e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.508, 1.1, 1.6968),  # 1
    (10.717, 1.0, None),
    (INF, 1.02, None),
    (-13.463, 0.4, 1.69895),
    (4.776, 1.39, 1.83481),  # 5
    (-9.237, 0.16, None),
    (-16.299, 0.43, 1.5311),
    (-187.887, 1.34, None),
    (-2.854, 0.86, 1.92286),
    (-4.834, 0.42, None),  # 10
    (-4.029, 0.55, 1.5311),
    (-5.433, 0.15, None),
    (132.002, 2.5, 2.001),
    (-13.257, 4.1799, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12256135B2/example-4")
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
