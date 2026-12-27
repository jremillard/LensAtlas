"""US11947078B2/embodiment-1: miniature camera lens, 9 elements, 6.729 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.729 / 1.6
HALF_FIELD = 41.13

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.502, None),  # 1: stop
    (3.252, 1.076, (1.5441, 55.93)),
    (17.471, 0.05, None),
    (19.902, 0.32, (1.6032, 28.29)),
    (19.213, 0.08, None),  # 5
    (4.648, 0.387, (1.68, 18.4)),
    (3.208, 0.489, None),
    (-22.68, 0.227, (1.68, 18.4)),
    (-22.705, 0.092, None),
    (18.822, 0.552, (1.5441, 55.93)),  # 10
    (66.165, 0.436, None),
    (18.694, 0.547, (1.5441, 55.93)),
    (-136.523, 0.15, None),
    (-4.537, 0.57, (1.6359, 23.82)),
    (-7.874, 0.228, None),  # 15
    (3.359, 0.795, (1.5441, 55.93)),
    (49.834, 1.3, None),
    (-7.268, 0.649, (1.5441, 55.93)),
    (4.516, 0.5, None),
    (INF, 0.21, (1.5168, 64.17)),  # 20
    (INF, 0.131, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.11534, -5.1897e-04, 3.6696e-04, -6.4562e-04, 6.5778e-04, -3.7313e-04, 1.1557e-04, -1.8574e-05, 1.2327e-06, -5.4219e-09),
    3: (22.731, -2.5309e-03, -1.0409e-02, 1.1247e-02, -5.1451e-03, 1.2123e-03, -1.2575e-04, -8.0938e-07, 6.009e-07, 6.8322e-08),
    4: (-48.466, 1.0495e-02, -1.4297e-02, 1.0915e-02, -3.8124e-03, 6.0112e-04, -2.8935e-05, 7.4113e-06, -4.0362e-06, 5.3293e-07),
    5: (4.4138, 2.6904e-02, -3.3701e-02, 2.8933e-02, -1.7509e-02, 7.649e-03, -2.345e-03, 4.6939e-04, -5.489e-05, 2.9095e-06),
    6: (-0.85166, -5.8803e-03, -1.1959e-02, 8.289e-03, -2.7109e-03, 5.7637e-04, -1.2955e-04, 2.5718e-05, -2.1914e-06, -2.4062e-08),
    7: (1.4659, -2.8102e-02, 2.0675e-02, -3.4097e-02, 3.4172e-02, -2.1035e-02, 8.1033e-03, -1.9201e-03, 2.5691e-04, -1.4982e-05),
    8: (-3.5936, 5.595e-05, -8.1722e-04, -9.4022e-05, -1.2845e-06, 2.4679e-07, 1.8013e-07, 3.5326e-07, 1.6659e-07, -1.5104e-08),
    9: (-5.6105, 4.8779e-04, -1.0446e-04, 3.0702e-07, 3.1801e-06, -1.0303e-06, -1.2322e-06, -5.3441e-07, -6.9316e-08, 7.7443e-08),
    10: (86.794, -7.5084e-03, -1.5037e-02, 2.9861e-02, -3.4167e-02, 2.3677e-02, -1.0258e-02, 2.7127e-03, -4.0146e-04, 2.5453e-05),
    11: (999.82, -1.818e-02, 4.7052e-05, 7.5281e-03, -1.0926e-02, 7.3471e-03, -2.8717e-03, 6.6401e-04, -8.4358e-05, 4.5295e-06),
    12: (32.527, -3.8507e-02, 2.0982e-02, -1.5647e-02, 8.8266e-03, -3.3391e-03, 7.6493e-04, -1.0099e-04, 7.1943e-06, -2.2054e-07),
    13: (993.36, -3.7143e-02, 2.1141e-02, -1.9757e-02, 1.0448e-02, -3.09e-03, 5.1834e-04, -4.72e-05, 2.0366e-06, -2.7124e-08),
    14: (-0.01352, 1.658e-02, -1.0778e-02, -1.6555e-03, 2.8293e-03, -9.6735e-04, 1.716e-04, -1.7398e-05, 9.5247e-07, -2.1795e-08),
    15: (4.2785, -2.2367e-03, -1.0735e-02, 6.3606e-03, -2.1496e-03, 4.6787e-04, -6.2059e-05, 4.8096e-06, -2.0052e-07, 3.4876e-09),
    16: (-0.67576, -1.3714e-02, 2.2227e-04, 1.0105e-04, -7.0311e-05, 1.1714e-05, -8.9081e-07, 3.5419e-08, -7.1723e-10, 5.8212e-12),
    17: (30.819, 2.1037e-02, -6.0296e-03, 9.5976e-04, -1.3771e-04, 1.4697e-05, -9.7225e-07, 3.7021e-08, -7.4105e-10, 6.0145e-12),
    18: (-3.4997, -3.2322e-02, 5.3096e-03, -4.7206e-04, 3.7378e-05, -2.6527e-06, 1.3354e-07, -4.1251e-09, 6.9683e-11, -4.9383e-13),
    19: (-0.61934, -3.2182e-02, 5.5241e-03, -7.9032e-04, 8.1102e-05, -5.5212e-06, 2.3846e-07, -6.255e-09, 9.1e-11, -5.6455e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11947078B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
