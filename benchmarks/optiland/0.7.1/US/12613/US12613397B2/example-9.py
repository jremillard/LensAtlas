"""US12613397B2/example-9: camera lens, 14 elements, 56.66 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.66 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-55.501, 1.5004, (1.77592, 29.53)),  # 1
    (61.5344, 3.5005, None),
    (78.1408, 7.7883, (1.92804, 35.2)),
    (-63.7904, 9.08, None),
    (52.9119, 6.0001, (1.497, 81.54)),  # 5
    (-160.5984, 4.6399, None),
    (-221.29, 2.5309, (1.56448, 62.52)),
    (-82.3543, 1.2105, (1.7888, 28.43)),
    (28.8519, 4.089, (2.00272, 19.32)),
    (85.1135, 4.4229, None),  # 10
    (INF, 4.9244, None),  # 11: stop
    (-45.5044, 1.5003, (1.77569, 50.43)),
    (-57.0757, 1.5711, None),
    (-38.4878, 1.2705, (1.5898, 39.02)),
    (53.1569, 6.5197, (1.69563, 56.72)),  # 15
    (-39.5618, 0.5005, None),
    (-815.3912, 1.25, (1.632, 34.86)),
    (51.2051, 10.0103, (1.497, 81.54)),
    (-31.3936, 1.5, None),
    (54.3351, 7.0963, (1.97058, 30.94)),  # 20
    (-82.7481, 1.5104, (1.738, 32.33)),
    (30.2278, 11.7693, None),
    (-129.4484, 3.3179, (1.68948, 31.02)),
    (1770.613, 17.5024, None),
    (INF, 3.2, (1.5168, 64.2)),  # 25
    (INF, 1.1025, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    12: (0.0, -8.1254829e-07, 1.0942583e-08, -3.6270204e-11, -9.7745712e-14, -4.2644969e-16, 3.7859614e-19, 9.2818476e-21, -4.847155e-23, 1.0408949e-25),
    13: (0.0, 1.0256715e-05, 1.4345714e-08, 1.5201345e-11, -2.5640286e-13, -4.0303831e-16, 2.1184988e-18, 6.1927584e-21, -3.0825363e-23, 3.568611e-26),
    23: (0.0, -3.5841263e-05, 4.0072728e-08, -1.5619767e-10, 4.027766e-13, -6.325535e-16, -8.7255408e-19, 2.7326649e-21, 9.5716566e-25, -6.5038608e-27),
    24: (0.0, -3.4327199e-05, 3.8082172e-08, -4.9820793e-11, -7.0011533e-14, 3.7726709e-16, -5.7212545e-19, -1.4526951e-22, 1.0353526e-24, -5.6582908e-28),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-9")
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[23:-1])
)
print(json.dumps(out))
