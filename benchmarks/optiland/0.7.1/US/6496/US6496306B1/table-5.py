"""Lithography lens with a mirror, 193 nm, NA 0.7, table 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.1933  # um
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ROWS = [  # radius, thickness, index
    (443.397, 16.0, 1.560326),  # 1
    (-3263.101, 513.967, None),
    (510.641, 35.0, 1.560326),
    (-953.685, 12.327, None),
    (-534.546, 15.0, 1.560326),  # 5
    (1546.359, 27.623, None),
    (-295.422, 15.0, 1.560326),
    (-1911.545, 32.819, None),
    (-212.072, 15.0, 1.560326),
    (-404.269, 12.229, None),  # 10
    (-279.883, -12.229, "mirror"),
    (-404.269, -15.0, 1.560326),
    (-212.072, -32.819, None),
    (-1911.545, -15.0, 1.560326),
    (-295.422, -27.623, None),  # 15
    (1546.359, -15.0, 1.560326),
    (-534.546, -12.327, None),
    (-953.685, -35.0, 1.560326),
    (510.641, -422.967, None),
    (INF, 109.448, "mirror"),  # 20
    (338.847, 28.0, 1.560326),
    (-769.85, 31.9, None),
    (1373.814, 18.0, 1.560326),
    (-915.108, 37.909, None),
    (-239.573, 15.0, 1.560326),  # 25
    (279.202, 6.538, None),
    (301.416, 46.477, 1.560326),
    (-437.969, 1.0, None),
    (722.212, 30.074, 1.560326),
    (-1063.807, 23.211, None),  # 30
    (381.419, 19.0, 1.560326),
    (193.859, 52.872, None),
    (-235.061, 17.0, 1.560326),
    (-412.453, 1.0, None),
    (990.052, 40.0, 1.560326),  # 35
    (-337.53, 95.112, None),
    (529.636, 30.0, 1.560326),
    (-2080000.0, 1.0, None),
    (264.737, 20.0, 1.560326),
    (173.477, 55.898, None),  # 40
    (-213.164, 19.0, 1.560326),
    (-478.343, 127.971, None),
    (-384.253, 29.998, 1.560326),
    (-241.972, 1.0, None),
    (381.178, 17.0, 1.560326),  # 45
    (218.858, 11.314, None),
    (296.282, 43.0, 1.560326),
    (-966.118, 1.0, None),
    (230.57, 18.5, 1.560326),
    (172.88, 14.657, None),  # 50
    (271.493, 30.0, 1.560326),
    (-49526.0, 4.0, None),
    (INF, 0.0, None),
    (156.048, 36.0, 1.560326),
    (474.86, 12.986, None),  # 55
    (-4892.676, 20.0, 1.560326),
    (-452.665, 0.1, None),
    (-711.904, 34.541, 1.560326),
    (122.051, 9.933, None),
    (171.475, 33.021, 1.560326),  # 60
    (-967.318, 0.1, None),
    (112.494, 72.297, 1.501436),
    (3642.643, 0.1, None),
    (250.427, 26.033, 1.501436),
    (-500.0, 15.0, None),  # 65
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6496306B1/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
