"""US12754396B2/example-7: wide-angle lens, 18 elements, 24.257 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 24.257 / 2.55
HALF_FIELD = 49.4514

ROWS = [  # radius, thickness, (index, Abbe number)
    (30.5125, 1.5, (1.8061, 40.7)),  # 1
    (16.2524, 3.8356, None),
    (24.4902, 1.5, (1.55332, 71.7)),
    (16.3786, 9.7096, None),
    (-69.2156, 1.7607, (1.437, 95.1)),  # 5
    (27.3539, 0.01, (1.56732, 42.8)),
    (27.3539, 6.7489, (1.85451, 25.2)),
    (-381.0535, 1.6553, None),
    (-39.6201, 2.9529, (1.92119, 24)),
    (47.9795, 0.3, None),  # 10
    (26.4095, 10.0, (1.81055, 41.1)),
    (-84.4315, 2.5553, None),
    (37.4349, 1.2, (1.6896, 31.1)),
    (18.4764, 0.01, (1.56732, 42.8)),
    (18.4764, 6.6839, (1.55032, 75.5)),  # 15
    (-25.7563, 0.3, None),
    (INF, 1.2395, None),  # 17: stop
    (120.3554, 2.8421, (1.98612, 16.5)),
    (-77.413, 0.6014, None),
    (-48.6424, 1.1, (1.68948, 31)),  # 20
    (29.3668, 8.6771, None),
    (-133.8294, 3.5039, (1.6935, 53.2)),
    (-33.1144, 0.3, None),
    (308.2462, 6.9443, (1.8042, 46.5)),
    (-27.9059, 0.3, None),  # 25
    (-53.1993, 1.4445, (1.77047, 29.7)),
    (58.8314, 1.7982, None),
    (236.4087, 1.5, (1.85883, 30)),
    (34.1984, 0.01, (1.56732, 42.8)),
    (34.1984, 10.0, (1.497, 81.6)),  # 30
    (-943.3438, 15.8, None),
    (INF, 1.8, (1.5168, 64.2)),
    (INF, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.67399e-05, -2.47601e-07, 8.85683e-10, -1.39713e-12, 0.0),
    4: (0.0, 4.85467e-05, -2.63094e-07, -2.02109e-11, 3.89121e-12, -2.08238e-14),
    11: (0.0, 9.36748e-06, 5.17976e-08, 1.08073e-10, 1.99184e-13, -7.63348e-16),
    12: (0.0, 3.68431e-05, 1.86544e-08, 2.0013e-09, -1.46863e-11, 5.98419e-14),
    20: (0.0, 3.90862e-06, -4.65962e-08, 6.186e-10, -3.14226e-12, 0.0),
    21: (0.0, 4.54168e-06, -3.83384e-08, 3.95795e-10, -1.94339e-12, 0.0),
    22: (0.0, 2.95662e-06, 8.18846e-08, -5.1227e-11, -5.58432e-13, -1.18581e-15),
    23: (0.0, 2.25409e-05, 6.39758e-08, 2.29688e-10, -1.40623e-12, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12754396B2/example-7")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 31, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[30:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
