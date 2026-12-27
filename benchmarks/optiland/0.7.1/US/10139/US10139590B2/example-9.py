"""US10139590B2/example-9: miniature camera lens, 6 elements, 6.561 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.561 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (-17.1041, 0.85, (1.58913, 61.13)),  # 1
    (7.20431, 1.723, None),
    (-1000.0, 3.453, (1.53156, 55.12)),
    (-9.02103, 2.328, None),
    (INF, 0.974, None),  # 5: stop
    (11.32842, 3.6, (1.755, 52.32)),
    (-11.32842, 0.251, None),
    (8.53276, 1.172, (1.6336, 23.61)),
    (3.22088, 0.741, None),
    (8.38183, 3.629, (1.53156, 55.12)),  # 10
    (-7.68288, 0.757, None),
    (10.17482, 1.273, (1.6336, 23.61)),
    (5.32033, 0.5, None),
    (INF, 0.9, (1.5168, 64.2)),
    (INF, 2.791, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    3: (3.9999576, 4.8930671e-19, -1.5513667e-04, -8.8362056e-04, 6.6557494e-04, -1.3116044e-04, -6.2736471e-05, 3.079442e-05, 4.031147e-07, -2.0705051e-06, 1.666294e-07, 6.418238e-08, -7.8360473e-09, -7.9852786e-10, 1.1543761e-10),
    4: (-5.7260137, -4.4408921e-19, -1.0929871e-03, -2.1770563e-04, 8.3897143e-05, 6.5856857e-05, -3.8979524e-05, 1.6664275e-06, 3.4125827e-06, -5.9422873e-07, -1.0487441e-07, 2.8449829e-08, 7.4449014e-10, -4.2604966e-10, 1.1243345e-11),
    8: (-4.1949383, 0.0, -7.7891815e-03, -2.7438018e-03, 2.1121789e-03, -1.8988314e-04, -2.1720469e-04, 8.005924e-05, 5.8866513e-06, -7.4975245e-06, 4.5360057e-07, 3.0335696e-07, -3.3450357e-08, -4.5669248e-09, 5.9733694e-10),
    9: (-0.72347702, 0.0, -1.3863581e-02, -2.8909395e-03, 2.4978266e-03, 1.1711152e-04, -4.1996307e-04, 7.1830006e-05, 4.2914292e-05, -1.2396322e-05, -2.1770217e-06, 7.5884252e-07, 4.2066041e-08, -1.6585832e-08, 7.7384212e-11),
    10: (0.0884169, 4.4561791e-18, -2.9202389e-04, -3.0270732e-04, 9.8640063e-05, -4.5534526e-05, -4.6249988e-05, 4.6876363e-05, 5.191825e-06, -5.9619194e-06, -1.6188278e-07, 2.7593094e-07, 1.760939e-09, -4.5558196e-09, -1.6349449e-12),
    11: (-5.915208, -2.5090343e-18, -2.1877042e-03, -7.4501025e-04, 1.2258394e-03, 1.2619031e-05, -2.5821351e-04, 5.7751667e-05, 2.0687125e-05, -8.5249452e-06, -2.3926742e-07, 4.5631944e-07, -3.8641368e-08, -8.5566158e-09, 1.2107243e-09),
    12: (-0.08392867, -3.4731508e-18, -6.4858467e-03, -2.9508051e-03, -6.3368766e-04, 3.4016607e-03, -1.3193866e-03, -4.870957e-04, 4.1348589e-04, -2.9931602e-05, -3.8501061e-05, 9.0645818e-06, 7.2439751e-07, -4.2543878e-07, 3.6109538e-08),
    13: (-1.68889559, 7.1062946e-18, -7.4337374e-03, -1.0602737e-03, 1.1813074e-03, -5.9775725e-05, -8.1016764e-05, 1.2375254e-05, 1.0201455e-06, -3.1955005e-07, 3.3840844e-08, 5.8832804e-09, -2.4667754e-09, -4.015149e-11, 3.8487625e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10139590B2/example-9")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
