"""Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.157  # um
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 72.674  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-7.25239, -4.701121e-09, -6.090134e-13, -1.267089e-17, 8.02917e-22, -4.085486e-25, 1.924786e-29),
    4: (0.0, -4.766887e-08, 2.462294e-12, -9.893034e-17, 6.719603e-21, -2.271393e-25, 1.177205e-30),
    5: (0.0, 2.116808e-09, -1.611319e-13, 1.025091e-15, 5.09115e-19, -1.657547e-23, 6.847636e-27),
    7: (0.0, -6.712584e-09, -8.093063e-13, 2.887582e-17, 9.870124e-20, -1.029026e-23, 8.65476e-28),
    9: (0.0, 2.116808e-09, -1.611319e-13, 1.025091e-15, 5.09115e-19, -1.657547e-23, 6.847636e-27),
    10: (0.0, 7.054971e-10, 2.418241e-14, 1.839107e-18, -7.963029e-23, 4.433871e-28, 2.201312e-32),
    12: (0.0, 4.707819e-09, -2.189427e-14, 1.973642e-18, -1.068343e-23, -2.065745e-27, 5.11872e-32),
    13: (0.0, 8.092928e-10, -6.294695e-14, 1.464461e-18, 1.870403e-23, -3.513181e-27, 7.676071e-32),
    15: (0.0, -1.344505e-07, 1.853632e-12, 1.650439e-16, -1.056871e-20, -1.436354e-25, -9.351577e-30),
    18: (5.660213, 2.805319e-08, -5.963359e-11, 5.837059e-17, 8.48348e-19, -2.758585e-22, 2.006196e-26),
    20: (-0.5463452, -1.33577e-07, -8.743479e-13, 4.818362e-15, 2.569222e-20, -2.770624e-22, -8.035716e-26),
    22: (-1.401348, -4.899966e-08, 2.339115e-11, -1.429818e-14, -1.677957e-18, 1.983183e-21, -1.380364e-25),
    24: (0.0, 3.153044e-07, -8.376396e-12, 1.928547e-14, -5.705932e-18, -4.390899e-23, 5.287086e-26),
    26: (0.6648275, -1.189888e-07, 6.781855e-12, -1.430235e-14, 3.880028e-18, 3.573891e-21, 2.151859e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-593.057, 25.376, 1.56),  # 1
    (-320.774, 1.0, None),
    (463.082, 27.632, 1.56),
    (-613.991, 281.867, None),
    (-109.249, 18.0, 1.56),  # 5
    (-961.687, 9.159, None),
    (-178.361, -9.159, "mirror"),
    (-961.687, -18.0, 1.56),
    (-109.249, -266.071, None),
    (1622.171, 305.23, "mirror"),  # 10
    (-1660.654, 24.024, 1.56),
    (-365.238, 1.0, None),
    (347.111, 47.0, 1.56),
    (-1881.176, 410.002, None),
    (8178.667, 26.178, 1.56),  # 15
    (-212.848, 75.049, None),
    (INF, 15.536, None),
    (268.041, 33.816, 1.56),
    (-186.462, 1.0, None),
    (87.102, 20.173, 1.56),  # 20
    (350.675, 1.0, None),
    (156.475, 21.218, 1.56),
    (86.116, 6.639, None),
    (168.945, 20.602, 1.56),
    (-165.909, 1.0, None),  # 25
    (105.283, 20.915, 1.56),
    (-743.988, 12.141, None),  # 27
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6995918B2/example-3")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
