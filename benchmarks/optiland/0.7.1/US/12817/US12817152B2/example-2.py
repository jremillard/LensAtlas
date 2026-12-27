"""US12817152B2/example-2: camera lens, 8 elements, 43.691 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 43.691 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (19.68511, 0.889, (1.59551, 39.22)),  # 1
    (10.03094, 4.056, (1.72916, 54.68)),
    (38.77968, 4.561, None),
    (INF, 4.506, None),  # 4: stop
    (-18.58994, 0.71, (1.6398, 34.47)),  # 5
    (29.16481, 2.456, (1.6968, 55.53)),
    (-121.45393, 0.218, None),
    (263.60213, 2.927, (1.85135, 40.1)),
    (-32.94852, 6.361, None),
    (-34.30228, 5.067, (1.51633, 64.06)),  # 10
    (-35.89308, 6.207, None),
    (-18.21635, 1.05, (1.48749, 70.24)),
    (-133.03242, 0.12, None),
    (-481.05573, 4.566, (2.001, 29.13)),
    (-71.23898, 5.982, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A22
    8: (0.0, 9.0191175e-08, 1.3384186e-05, 2.6197106e-07, 1.6202076e-07, 5.2103919e-08, -3.6078795e-09, 9.1896159e-10, -7.9960662e-11, -1.1878563e-11, 7.7395673e-13, -3.7480737e-14, 9.9227095e-15, -1.188171e-15, 1.7815666e-16, -4.2485929e-17, 5.1379766e-18, -2.3719193e-19, -2.3808687e-21, 5.1083832e-22, -1.0429335e-23),
    9: (0.0, -3.4761958e-08, 5.3808203e-05, -8.1873907e-08, 1.4928541e-07, -1.6572746e-08, 1.9602489e-08, -9.6243797e-10, 3.229772e-11, -1.5808082e-11, 4.5059402e-13, 6.7778093e-14, -2.0065563e-15, -5.5390971e-16, -4.8607073e-17, 1.5963363e-17, -7.1714879e-19, -4.7042432e-20, 4.1525953e-21, -2.4966585e-23, -3.0394304e-24),
    10: (0.0, 2.0487431e-07, -3.1981259e-05, 2.1531066e-07, -1.0676284e-08, 1.4290445e-08, 2.0450691e-10, 5.4223681e-12, 8.1179314e-12, -1.0337662e-12, -7.0079471e-15, 4.2738975e-15, -6.4829251e-18, -2.2077658e-17, 6.3530952e-19, 4.3239247e-20, 3.0387317e-21, -9.5822216e-22, 7.0071881e-23, -2.3111897e-24, 3.0012473e-26),
    11: (0.0, 1.5403208e-07, -4.4877996e-05, 1.5337084e-07, -9.5592594e-08, 1.0371178e-08, -1.0856993e-09, 5.9046063e-11, 2.6910103e-13, -4.087568e-13, 2.4595092e-14, -1.1058284e-15, 5.5142172e-17, -1.6718859e-18, 2.1910776e-19, -3.8473854e-20, 2.3366115e-21, -1.5771057e-23, -3.8507583e-24, 1.5307614e-25, -1.8174918e-27),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12817152B2/example-2")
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
