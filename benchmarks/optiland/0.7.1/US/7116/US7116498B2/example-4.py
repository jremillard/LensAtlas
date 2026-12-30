"""Ultra wide projection lens with a curved mirror, 6.315 mm, F/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.75803, -6.15235e-08, 5.75012e-12, -7.00202e-17, 0.0),
    3: (-12.92508, -4.43591e-08, 2.1072e-12, -2.33211e-18, -1.25537e-21),
    4: (1.75803, -6.15235e-08, 5.75012e-12, -7.00202e-17, 0.0),
    6: (-1.45678, 9.42139e-06, -3.72048e-10, 3.67301e-12, -1.22045e-14),
    18: (0.0, -5.66947e-06, -2.90501e-09, -4.5629e-11, 1.23761e-13),
    25: (1.608862, 2.90817e-06, 5.58643e-10, -7.511e-12, 3.30174e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -185.0, "mirror"),  # 1
    (-264.535, -15.0, 1.49744),
    (-138.71, 15.0, "mirror"),
    (-264.535, 70.05, None),
    (51.686, 2.967, 1.5251),  # 5
    (24.344, 17.976, None),
    (-96.936, 2.318, 1.84666),
    (46.115, 6.948, None),
    (INF, 80.835, 1.5168),
    (INF, 0.195, None),  # 10
    (262.123, 28.1, 1.834),
    (-186.456, 13.412, None),
    (67.426, 11.123, 1.834),
    (166.51, 49.698, None),
    (53.729, 2.453, 1.713),  # 15
    (91.801, 0.1, None),
    (INF, 4.775, None),
    (1577.829, 5.945, 1.8061),
    (88.332, 2.825, None),
    (-86.808, 2.559, 1.80518),  # 20
    (113.09, 0.507, None),
    (52.397, 8.767, 1.497),
    (-28.34, 0.107, None),
    (-831.833, 2.559, 1.8061),
    (54.443, 25.407, None),  # 25
    (107.56, 8.203, 1.497),
    (-97.807, 0.107, None),
    (125.792, 9.268, 1.497),
    (-71.509, 5.0, None),
    (INF, 35.5, 1.5168),  # 30
    (INF, 23.0, 1.84666),
    (INF, 1.0, 1.4601),
    (INF, 0.7, 1.5168),
    (INF, 1.035598, None),  # 34
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7116498B2/example-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
