"""US12498542B2/example-3: wide-angle lens, 11 elements, 10.37 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 10.37 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (118.5208, 2.6649, (1.51633, 64.14)),  # 1
    (15.3493, 6.5164, None),
    (62.6303, 1.021, (1.72903, 54.04)),
    (11.8886, 1.786, None),
    (10.0003, 3.5835, (1.963, 24.11)),  # 5
    (9.5411, 3.1375, None),
    (107.4752, 1.0794, (1.8061, 40.73)),
    (18.7375, 0.1575, None),
    (17.0609, 3.1116, (1.95906, 17.47)),
    (13.7356, 4.9979, (1.57135, 52.95)),  # 10
    (-11.4335, 0.0768, None),
    (INF, 1.1, None),  # 12: stop
    (12.2165, 3.2874, (1.95906, 17.47)),
    (10.3821, 1.1462, (1.497, 81.54)),
    (15.6509, 0.6951, None),  # 15
    (-52.0202, 1.8465, (1.88202, 37.22)),
    (-10.2435, 0.6584, None),
    (-9.3478, 3.5247, (1.69895, 30.13)),
    (34.8558, 5.5559, (1.618, 63.32)),
    (-11.9013, 15.1205, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (-4.3643193, 9.1099135e-04, 4.2827226e-04, 4.904874e-04, -1.6454392e-04, 1.7408845e-05, -4.0949279e-07, -1.4924199e-08, -4.4871008e-09, 4.2021201e-10, -2.4412777e-11, 9.5961569e-12, -1.3265218e-12, 7.3074975e-14, -1.498535e-15),
    4: (0.415026, 1.0231934e-03, 1.3150195e-03, -4.5660051e-04, 3.939803e-04, -1.4247246e-04, 2.3249989e-05, -1.5661041e-06, -2.5074084e-08, 1.3565403e-08, -2.3073506e-09, 3.4471123e-10, -3.0196603e-11, 1.2941554e-12, -2.0778937e-14),
    7: (2.118324, 1.8940376e-04, -1.4330443e-04, -9.7177091e-05, 2.8167435e-05, -2.0141223e-06, -6.4025783e-07, 7.1334778e-09, 2.2656617e-08, -2.4393327e-09, 2.3089453e-09, -8.7087105e-10, 1.3105215e-10, -9.1944428e-12, 2.4084101e-13),
    8: (-3.3038632, 1.4790621e-05, 1.1773709e-04, -3.6046819e-04, 1.6151258e-04, -2.7423792e-05, -3.1199823e-06, 1.579897e-06, -5.4228749e-08, -3.7440537e-08, 4.9439954e-09, -6.9299625e-11, -1.0329437e-11, -2.8152351e-12, 3.4292901e-13),
    16: (5.7372586, -3.5807161e-04, 5.6050113e-04, -2.7928817e-04, 1.0503516e-04, -1.700636e-05, -5.276998e-07, 6.0807018e-07, 1.1305924e-08, -9.6520125e-09, -5.5404723e-09, 1.5163181e-09, -1.0703879e-10, 1.589125e-11, -2.7013721e-12),
    17: (0.1846609, 2.0301859e-04, 4.3373398e-06, 2.0952861e-04, -1.1253007e-04, 3.8951693e-05, -5.9073301e-06, 6.8950278e-09, 1.0560483e-07, -1.3361904e-09, -7.3658219e-10, -3.395245e-10, 8.0240776e-11, -1.915857e-12, -3.5871441e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-3")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
