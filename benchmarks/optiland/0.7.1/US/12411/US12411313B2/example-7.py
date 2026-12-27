"""US12411313B2/example-7: wide-angle lens, 17 elements, 14.16 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 14.16 / 1.44

ROWS = [  # radius, thickness, (index, Abbe number)
    (174.4159, 2.3, (1.51633, 64.06)),  # 1
    (29.2936, 6.2432, None),
    (51.4937, 0.87, (1.437, 95.1)),
    (14.0312, 9.3818, None),
    (-37.9043, 0.97, (1.437, 95.1)),  # 5
    (63.6908, 6.8493, (1.91082, 35.25)),
    (-28.7732, 0.5342, None),
    (-23.5572, 0.89, (1.7888, 28.43)),
    (39.7838, 2.9697, (1.87428, 39.53)),
    (-71.3564, 3.2628, None),  # 10
    (INF, 6.2776, None),  # 11: stop
    (-79.1855, 2.5, (1.4971, 81.56)),
    (-45.1424, 1.1053, None),
    (-52.6673, 0.97, (1.51832, 51.57)),
    (29.6944, 4.3857, (1.69465, 56.77)),  # 15
    (-92.5686, 3.423, None),
    (22.7912, 8.3627, (1.55032, 75.5)),
    (-22.0853, 1.0, (2.0509, 26.94)),
    (-44.1774, 0.1002, None),
    (63.3884, 3.4734, (1.95906, 17.47)),  # 20
    (-68.4689, 0.3641, None),
    (56.2948, 4.1915, (1.437, 95.1)),
    (-34.7044, 0.9, (1.95906, 17.47)),
    (72.6306, 2.1974, None),
    (-291.9501, 1.32, (1.8061, 40.73)),  # 25
    (692.5684, 3.0001, None),
    (-121.3798, 1.0, (1.89286, 20.36)),
    (-385.2528, 1.6979, (1.497, 81.54)),
    (-90.0784, 8.0, None),
    (INF, 2.85, (1.5168, 64.2)),  # 30
    (INF, 1.0907, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (0.0, 0.0, 4.3391934e-04, -8.6601964e-05, 5.6935655e-06, 7.0877127e-07, -1.2256328e-07, -3.0588423e-10, 9.6567494e-10, -3.006622e-11, -3.9481546e-12, 2.0951931e-13, 8.1254985e-15, -6.5800447e-16, -4.9821393e-18, 1.0204929e-18, -8.4582597e-21, -6.3333312e-22, 1.1335156e-23),
    2: (0.0, 0.0, 3.3575827e-04, -1.7646975e-05, -1.0333454e-05, 1.6170538e-06, 1.3549184e-07, -3.8270506e-08, -4.5594198e-10, 4.6159862e-10, -7.6743314e-12, -3.1911957e-12, 1.0053771e-13, 1.2783625e-14, -5.1595347e-16, -2.762806e-17, 1.2729248e-18, 2.4950415e-20, -1.2467505e-21),
    12: (0.0, 4.3481907e-20, -2.9817116e-05, 2.1430763e-06, -1.1431221e-06, 1.7247039e-07, 2.7366801e-08, -1.1548111e-08, 2.4789892e-10, 2.6519477e-10, -1.8564696e-11, -3.2396407e-12, 3.1721876e-13, 2.2319274e-14, -2.6867963e-15, -8.2007361e-17, 1.1693345e-17, 1.2491683e-19, -2.1017724e-20),
    13: (0.0, -1.392512e-20, -1.0427903e-05, -1.0528654e-05, 2.6241067e-06, -1.0784278e-08, -1.1250861e-07, 1.1513105e-08, 2.1330908e-09, -3.763158e-10, -1.7054414e-11, 5.7291657e-12, -2.0902173e-14, -4.6906811e-14, 1.3373325e-15, 1.9948548e-16, -8.6454384e-18, -3.4637422e-19, 1.8335735e-20),
    25: (0.0, -4.8874628e-20, 4.341022e-05, -2.445034e-05, 9.503387e-06, 1.9402365e-09, -4.9962263e-07, 4.11996e-08, 1.0996814e-08, -1.4371406e-09, -1.1243033e-10, 2.2124072e-11, 3.381656e-13, -1.7240465e-13, 2.6640899e-15, 6.3663344e-16, -2.0742044e-17, -7.9853345e-19, 3.2766899e-20),
    26: (0.0, -1.5421629e-19, 1.3869385e-04, -2.3102604e-05, 4.5800546e-07, 3.2099196e-06, -5.5141389e-07, -1.092256e-07, 2.9505518e-08, 1.2493513e-09, -7.3175109e-10, 1.5052641e-11, 9.3633726e-12, -5.6462408e-13, -5.477923e-14, 5.6338664e-15, 4.7128681e-17, -1.9502253e-17, 5.555708e-19),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12411313B2/example-7")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
print(json.dumps(out))
