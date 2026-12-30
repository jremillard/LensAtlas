"""Lithography lens with aspheric surfaces for 157 nm, NA 0.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157624  # um
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 55.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.27515e-07, 9.94921e-12, -4.927e-16, 5.54636e-20, 2.11035e-24, 3.99019e-28),
    5: (0.0, -8.03956e-10, 3.19003e-13, 2.22399e-17, 5.84971e-21, -3.73576e-25, 7.97949e-29),
    14: (0.0, 2.25598e-08, -2.34895e-13, 6.24176e-18, 3.3346e-22, -1.10294e-26, 9.31768e-31),
    19: (0.0, 2.76204e-08, 3.44284e-12, 2.8845e-16, 2.69641e-20, 2.97751e-24, 1.90637e-28),
    22: (0.0, 4.32103e-08, -5.61223e-13, -2.19658e-17, 9.46389e-22, 8.20013e-27, -8.47779e-31),
    25: (0.0, -1.71489e-08, 5.86948e-14, -2.42163e-18, 8.02913e-23, -4.4579e-27, 2.6431e-31),
    39: (0.0, -4.30405e-08, 2.4769e-12, -3.60186e-17, -5.22555e-21, 4.93476e-25, -1.51028e-29),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1760.1477, 13.0, 1.5593067),  # 1
    (154.1222, 31.555, None),
    (-100.0051, 35.1768, 1.5593067),
    (-204.444, 0.2632, None),
    (-229.9998, 49.8862, 1.5593067),  # 5
    (-205.2327, 1.0, None),
    (-1022.41, 43.9568, 1.5593067),
    (-240.0184, 1.0, None),
    (305.3055, 43.3393, 1.5593067),
    (13811.516, 1.0, None),  # 10
    (260.0366, 49.9927, 1.5593067),
    (1061.5609, 1.6965, None),
    (201.2791, 44.9989, 1.5593067),
    (1264.2864, 1.0008, None),
    (746.263, 41.9997, 1.5593067),  # 15
    (554.5437, 9.6189, None),
    (-1904.611, 41.9988, 1.5593067),
    (100.884, 66.1124, None),
    (-133.6471, 13.1297, 1.5593067),
    (347.1443, 81.4331, None),  # 20
    (-191.2608, 47.9972, 1.5593067),
    (1567.7421, 6.8417, None),
    (2383.7446, 45.8049, 1.5593067),
    (-254.2886, 1.0005, None),
    (-826.9931, 27.1939, 1.5593067),  # 25
    (-318.6391, 1.0003, None),
    (812.6131, 58.9358, 1.5593067),
    (-339.1799, 3.0, None),
    (INF, 35.7374, None),
    (1993.9339, 60.0, 1.5593067),  # 30
    (-299.7702, 14.3166, None),
    (-250.3567, 31.9046, 1.5593067),
    (-409.2235, 1.0, None),
    (-3543.395, 36.4233, 1.5593067),
    (-493.5664, 1.0, None),  # 35
    (326.4763, 35.6384, 1.5593067),
    (2606.2523, 1.0, None),
    (150.1197, 55.0, 1.5593067),
    (339.1014, 6.399, None),
    (213.3769, 27.046, 1.5593067),  # 40
    (744.7389, 4.27, None),
    (-17499.23, 26.5, 1.5593067),
    (INF, 1.5001, None),
    (INF, 26.5, 1.5593067),
    (INF, 8.0001, None),  # 45
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6831731B2/example-3")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
