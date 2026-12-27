"""US10698182B2/example-5: camera lens, 10 elements, 18.539 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 18.539 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.49743, 1.0, (1.71174, 52.91)),  # 1
    (11.49424, 5.18, None),
    (26.54448, 2.456, (1.5168, 64.2)),
    (94.2617, 3.5, None),
    (-108.93185, 1.51, (1.61708, 33.87)),  # 5
    (13.29261, 4.0, (1.883, 39.22)),
    (-40.04275, 4.1, None),
    (INF, 4.435, None),  # 8: stop
    (-22.88672, 2.085, (1.73077, 40.5)),
    (-100.0, 0.4, None),  # 10
    (INF, 4.553, (1.75449, 53.31)),
    (-11.62822, 0.62, (1.60818, 37.18)),
    (33.88938, 5.0, (1.78654, 49.35)),
    (-15.31297, 2.0, None),
    (-199.97329, 0.54, (1.77513, 26.24)),  # 15
    (31.48223, 6.475, None),
    (90.02046, 2.1, (1.618, 63.33)),
    (INF, 11.003, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.001, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 5.3606594e-04, -5.6078921e-04, 3.3774648e-04, -1.0276433e-04, 1.0550517e-05, 2.5595755e-06, -7.9875431e-07, 2.4728005e-08, 1.5511262e-08, -1.6566863e-09, -9.5003171e-11, 2.093582e-11, -2.3901723e-13, -8.9681366e-14, 3.1883731e-15, 4.3179666e-17, 0.0, 0.0),
    4: (0.0, -7.9030322e-19, -1.6356097e-04, 1.6522255e-04, -6.0963226e-05, 6.1380484e-06, 2.1244755e-06, -5.7362891e-07, -7.0545237e-09, 1.5103084e-08, -8.2829577e-10, -1.8599761e-10, 1.6747148e-11, 1.0712189e-12, -1.2737397e-13, -2.1977196e-15, 3.4252315e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, 1.4335917e-04, -5.7605432e-05, 3.5275058e-05, -4.331068e-06, -2.8340339e-06, 6.7894204e-07, 1.1128504e-07, -4.7933642e-08, -8.50599e-10, 1.8931647e-09, -9.5353809e-11, -4.0205855e-11, 2.4208992e-12, 4.8740687e-13, 4.880304e-14, -2.1080645e-14, 1.2929467e-15),
    10: (0.0, 3.5069803e-04, 7.1671745e-05, 1.5195903e-05, 3.5704519e-05, -1.0265706e-05, -2.5834907e-06, 1.2422874e-06, 5.5504231e-08, -7.617356e-08, 2.8367934e-09, 2.6403771e-09, -2.094528e-10, -5.3015453e-11, 5.5905349e-12, 5.6230981e-13, -6.8796588e-14, -2.5677751e-15, 3.412553e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698182B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
