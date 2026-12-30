"""Camera lens, 8 elements, 19.155 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.96  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    9: (3.76267672, -5.70636004e-05, 6.31322991e-05, -4.99384464e-05, 4.53276044e-06, 7.0270993e-07, 2.16335454e-07, -1.01973299e-07, 4.87947458e-09, 6.28864718e-10, 9.44440825e-11, -5.56368924e-12, -6.36575533e-12, 7.84831353e-13, -1.66476918e-14),
    10: (-1154.48297732, 0.000516014392, -0.00025737928, 9.63037754e-06, 1.36365163e-05, -1.35152204e-06, -8.36407696e-08, -2.80335662e-08, 7.15547788e-09, 2.17661316e-10, -4.11255102e-11, -1.44091129e-12, -3.93136758e-12, 4.93771098e-13, 1.50458813e-16),
    13: (-11.0, 0.00144374813, -0.00470276848, 0.00126192021, -8.95877705e-05, -3.58500972e-06, -8.79993883e-07, 3.16112436e-07, -1.53761147e-08, -7.72752505e-10, 1.05279542e-11, 0.0, 0.0, 0.0, 0.0),
    14: (-10.31945544, 0.000339093757, -0.000613227765, 0.000176064166, -6.45501592e-06, -1.42219886e-06, 1.90066843e-07, 3.9161008e-08, -2.02381642e-08, 2.65132961e-09, -1.12120754e-10, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-143.4302, 1.2, 1.517417),  # 1
    (11.6703, 5.5, None),
    (20.6147, 2.7, 1.834),
    (2742.1811, 3.38, None),
    (INF, 3.6, None),  # 5
    (41.5164, 0.86, 1.647689),
    (9.0026, 5.5, 1.804),
    (-42.0839, 0.59, None),
    (29.8087, 2.4, 1.80348),
    (-141.6629, 0.4, None),  # 10
    (INF, 0.8, 1.92286),
    (16.545, 3.38, None),
    (-7.2645, 1.9, 1.80348),
    (-12.0, 0.2, None),
    (49.742, 6.5, 1.882997),  # 15
    (-30.3632, 6.0, None),
    (INF, 2.7, 1.51633),
    (INF, 3.439707, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8964312B2/example-8")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
