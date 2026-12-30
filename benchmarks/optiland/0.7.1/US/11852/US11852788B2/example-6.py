"""Wide-angle lens, 5 elements, 3.08 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.1481335, -0.07241478, 0.1407488, -0.2392969, 0.2567578, -0.1534367, 0.03389416, 0.0, 0.0),
    2: (0.0, 0.2326361, 0.6221543, -5.292667, 29.3025, -100.2461, 216.6304, -285.1396, 208.6787, -65.63896),
    4: (0.0, -0.01631833, 0.04172064, -0.4851245, 0.4728804, 3.766803, -18.92487, 37.42673, -37.19651, 14.79133),
    5: (0.9156547, 0.1211178, -0.33324, 1.542467, -6.258822, 17.50401, -31.59589, 34.82864, -21.23677, 5.492549),
    6: (0.0, -0.1036758, 0.26453, -1.262377, 3.969133, -8.007049, 10.07646, -7.69373, 3.264791, -0.5889189),
    7: (0.0, -0.1835762, 0.3849702, -1.062796, 2.301117, -3.424962, 3.296866, -1.958574, 0.6518552, -0.09282695),
    8: (11.40197, 0.01311887, 0.1176134, -0.2970809, 0.482751, -0.5029935, 0.343436, -0.1469118, 0.03539673, -0.003639312),
    9: (-3.249238, -0.1279772, 0.2173463, -0.2781895, 0.1680328, -0.0002024072, -0.06125502, 0.03626078, -0.008868151, 0.0008070907),
    10: (0.0, 0.03884332, 0.08130358, -0.3207436, 0.3998165, -0.3008751, 0.1484473, -0.04741905, 0.008789073, -0.0007022709),
    11: (0.0, 0.1768887, -0.2380775, 0.1325203, -0.03439833, -0.0002621375, 0.002638525, -0.0007001171, 7.931953e-05, -3.467365e-06),
    12: (-30.96007, -0.05316492, -0.1199028, 0.1231478, -0.05478334, 0.01418181, -0.002277111, 0.0002243364, -1.247082e-05, 3.004226e-07),
    13: (-4.636422, -0.1132005, 0.04789622, -0.01193621, 0.001261587, 0.000141089, -6.328158e-05, 8.388443e-06, -5.171248e-07, 1.250321e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.923, 0.3275, 1.544),  # 1
    (2.1568, 0.4433, None),
    (INF, 0.0359, None),
    (16.64, 0.7897, 1.535),
    (-1.3834, 0.025, None),  # 5
    (5.5562, 0.3157, 1.671),
    (2.5544, 0.5677, None),
    (-5.0081, 1.1892, 1.544),
    (-1.3069, 0.0361, None),
    (INF, 0.4, 1.671),  # 10
    (INF, 0.1591, None),
    (3.312, 0.595, 1.614),
    (1.0641, 0.6, None),
    (INF, 0.21, 1.517),
    (INF, 0.4056, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11852788B2/example-6")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
