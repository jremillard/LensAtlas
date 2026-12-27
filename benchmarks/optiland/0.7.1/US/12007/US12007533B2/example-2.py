"""US12007533B2/example-2: miniature camera lens, 7 elements, 4.25 mm, f/1.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.25 / 1.49
HALF_FIELD = 43.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.62, None),  # 1: stop
    (1.932, 0.7721, (1.56, 58.4)),
    (3.4875, 0.0533, None),
    (5.0989, 0.23, (1.67, 20.4)),
    (5.2059, 0.1673, None),  # 5
    (4.8064, 0.23, (1.62, 23.5)),
    (4.6844, 0.2561, None),
    (-94.2153, 0.5579, (1.55, 56.1)),
    (-6.676, 0.5188, None),
    (3.8124, 0.2943, (1.67, 20.4)),  # 10
    (3.2361, 0.1831, None),
    (9.6028, 0.5126, (1.55, 56.1)),
    (-3.574, 0.703, None),
    (-3.6772, 0.23, (1.54, 55.9)),
    (2.4874, 0.1693, None),  # 15
    (INF, 0.21, (1.52, 64.2)),
    (INF, 0.2421, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2279, -4.052e-03, -9.1336e-03, 2.6237e-02, -5.4901e-02, 7.0776e-02, -5.7063e-02, 2.7448e-02, -7.205e-03, 7.8036e-04),
    3: (-1.0, -8.4141e-02, -3.2966e-02, 1.5248e-01, -2.8155e-01, 3.7535e-01, -3.1817e-01, 1.5735e-01, -4.1297e-02, 4.4321e-03),
    4: (-2.4649, -9.3591e-02, -9.697e-03, 2.5677e-01, -5.4908e-01, 7.1628e-01, -5.9131e-01, 2.9312e-01, -7.874e-02, 8.7718e-03),
    5: (1.1841, -3.6037e-02, 5.0912e-02, 1.2075e-02, 1.1161e-01, -5.1198e-01, 7.8562e-01, -6.1339e-01, 2.4548e-01, -3.956e-02),
    6: (-2.7458, -5.885e-02, 3.9857e-02, -6.5528e-02, 7.4782e-02, -7.4184e-02, 5.4861e-02, -3.3972e-02, 1.8416e-02, -4.3715e-03),
    7: (6.04, -5.0053e-02, 3.0882e-02, -1.225e-01, 3.4609e-01, -6.3069e-01, 7.1293e-01, -4.8462e-01, 1.8435e-01, -2.9814e-02),
    8: (15.9105, -3.7223e-02, -1.3211e-02, 3.8181e-02, -1.2088e-01, 1.3855e-01, -5.282e-02, -3.4214e-02, 3.5641e-02, -8.4009e-03),
    9: (1.7366, -4.9812e-02, 1.0423e-02, -3.7867e-02, 6.052e-02, -7.1047e-02, 5.1514e-02, -2.2578e-02, 5.474e-03, -5.663e-04),
    10: (-1.5846, -4.3672e-02, -8.2404e-02, 1.3604e-01, -1.006e-01, 3.6506e-02, -4.7642e-03, -8.8852e-04, 3.5545e-04, -3.1648e-05),
    11: (-24.1217, 1.1078e-01, -2.95e-01, 3.0963e-01, -1.904e-01, 7.2274e-02, -1.7067e-02, 2.4258e-03, -1.8837e-04, 6.0781e-06),
    12: (0.9655, 1.3295e-01, -2.0125e-01, 1.3922e-01, -6.3134e-02, 2.0084e-02, -4.5892e-03, 7.0609e-04, -6.3033e-05, 2.4016e-06),
    13: (-0.2477, 1.1358e-01, -5.3768e-02, 8.263e-04, 1.121e-02, -5.6199e-03, 1.33e-03, -1.7067e-04, 1.1443e-05, -3.1493e-07),
    14: (-0.1672, -8.8973e-02, 4.5641e-02, -1.7157e-02, 6.2066e-03, -1.5605e-03, 2.3988e-04, -2.1664e-05, 1.0617e-06, -2.1873e-08),
    15: (-0.5367, -1.6231e-01, 8.8265e-02, -3.6968e-02, 1.0665e-02, -2.0617e-03, 2.5862e-04, -2.0052e-05, 8.6934e-07, -1.6072e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12007533B2/example-2")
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
