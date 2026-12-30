"""Camera lens, 4 elements, 4.44 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (11.24949206, 0.001526265682, -0.0005762155848, -0.0001048103068, 6.733293619e-06, -2.897881203e-06, -6.916478223e-06, 3.089912617e-06, -4.554195101e-07),
    2: (0.173582692, 0.0008544867933, 0.0004659104945, -0.0001073210421, -9.44947146e-05, -4.620313625e-05, -2.85647215e-06, 1.567066824e-05, -5.747018278e-06),
    3: (0.337688692, 0.0007196676139, -0.001361274811, 0.00190609666, -2.48831457e-05, -0.001243661461, 0.0008312049474, -0.0002055739185, 1.260958786e-05),
    4: (-10.193045329, -0.001952368044, 0.0008297910622, -0.0009117172982, -0.0004875147023, -9.765409396e-05, 0.001042960258, -0.0007046466571, 0.0001331407267),
    6: (-5.99072463, 0.002479755119, -0.000177562425, -0.002547610774, -0.003595799712, 0.001129350865, 0.0009279722127, -0.001257936373, 0.0003593368878),
    7: (3.856675263, 0.002972737887, -0.002373308829, -0.003327155786, -0.0003600846094, -0.0004086137953, -0.000292067438, 4.361280167e-05, 4.18836997e-05),
    8: (-7.015090716, -0.001359796507, 0.002153250397, 0.001258453685, -0.0001579655091, -0.0002814442015, -0.0001963489928, 0.0001085288852, -3.544283044e-05),
    9: (4.598304644, 0.001464976416, 0.005371762594, 0.0009222639365, 0.001008149623, -0.0003544860943, 0.0002275811782, -0.0001322513352, 1.587394636e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-130.9654, 0.9, 1.53391),  # 1
    (4.0913, 5.754, None),
    (6.371, 2.998, 1.69098),
    (-4.8659, 0.3, None),
    (INF, 1.146, None),  # 5
    (-1.7536, 0.701, 1.614),
    (10.0777, 0.201, None),
    (2.0947, 2.003, 1.53391),
    (-6.312, 4.529, None),
    (INF, 0.4, 1.5168),  # 10
    (INF, 0.5, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US8508862B2/example-7")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


def focal_length(lens):
    return value(lens.paraxial.f2())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
print(json.dumps(out))
