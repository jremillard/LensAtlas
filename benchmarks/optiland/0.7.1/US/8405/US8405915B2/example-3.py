"""US8405915B2/example-3: camera lens, 21 elements, 81.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (103.6585, 3.3, (1.79952, 42.2)),  # 1
    (70.3321, 11.5, (1.49782, 82.5)),
    (-857.8764, 0.1, None),
    (190.7087, 3.3, (1.49782, 82.5)),
    (476.9419, 12.354, None),  # 5
    (88.7228, 3.0, (1.84666, 23.8)),
    (62.1174, 9.3, (1.58913, 61.2)),
    (941.1159, 2.0, None),
    (812.8687, 2.0, (1.816, 46.6)),
    (54.5496, 4.4, None),  # 10
    (-150.4014, 2.0, (1.755, 52.3)),
    (38.1674, 6.8, (1.8081, 22.8)),
    (-214.5779, 1.9, None),
    (-70.5145, 2.0, (1.816, 46.6)),
    (124.9509, 52.6682, None),  # 15
    (50.7734, 5.2, (1.72916, 54.7)),
    (564.7327, 0.2, None),
    (48.4637, 7.8, (1.603, 65.4)),
    (1669.2624, 2.0, (1.84666, 23.8)),
    (51.7876, 0.4, None),  # 20
    (55.164, 5.4, (1.59201, 67)),
    (-176.9769, 6.877, None),
    (59.9693, 2.0, (1.834, 37.2)),
    (34.0018, 2.6, None),
    (-89.7301, 1.8, (1.7725, 49.6)),  # 25
    (43.2387, 2.6, (1.84666, 23.8)),
    (373.8436, 3.3, None),
    (INF, 19.8202, None),  # 28: stop
    (22.1543, 3.1, (1.58913, 61.2)),
    (43.7426, 4.0, None),  # 30
    (34.8785, 1.2, (1.84666, 23.8)),
    (21.9591, 0.9, None),
    (27.2307, 4.8, (1.48749, 70.5)),
    (-64.5303, 7.8087, None),
    (-31.6046, 1.5, (1.816, 46.6)),  # 35
    (32.9416, 4.5, (1.7552, 27.5)),
    (-98.0294, 54.938581, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (-0.8954, -2.443e-06, -1.3165e-09, 1.4951e-12, -2.4416e-15),
    33: (-1.3893, 2.4812e-06, -1.7862e-08, 1.2944e-10, -7.6888e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405915B2/example-3")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
