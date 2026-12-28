"""US11467380B2/embodiment-1: wide-angle lens, 5 elements, 1.442 mm, f/2.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 1.442 / 2.22
HALF_FIELD = 59.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.827, None),  # 1: stop
    (-2.614, 0.28, (1.545, 55.81)),
    (2.226, 0.543, None),
    (1.387, 0.696, (1.545, 55.81)),
    (-1.161, 0.054, None),  # 5
    (2.276, 0.211, (1.661, 20.53)),
    (1.303, 0.201, None),
    (-3.502, 0.573, (1.545, 55.81)),
    (-0.807, 0.046, None),
    (1.592, 0.355, (1.661, 20.53)),  # 10
    (0.706, 0.407, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.346, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.3945, 1.0916e+00, -2.8938e+00, 7.5213e+00, -1.6013e+01, 2.5333e+01, -2.8015e+01, 2.0131e+01, -8.3489e+00, 1.5034e+00),
    3: (7.4211, 1.268e+00, 3.0816e+00, -8.9854e+01, 9.0147e+02, -5.1905e+03, 1.8348e+04, -3.9236e+04, 4.6559e+04, -2.3616e+04),
    4: (-3.3839, 7.1046e-01, -4.151e+01, 1.3096e+03, -2.3342e+04, 2.5009e+05, -1.6505e+06, 6.5653e+06, -1.4427e+07, 1.3432e+07),
    5: (-0.94794, 5.9028e-01, -4.1386e+01, 7.1572e+02, -7.5013e+03, 5.1278e+04, -2.2948e+05, 6.4413e+05, -1.0233e+06, 6.9873e+05),
    6: (7.778, 2.7897e-01, -3.9977e+01, 5.8766e+02, -5.3111e+03, 3.1492e+04, -1.2257e+05, 2.9986e+05, -4.159e+05, 2.4813e+05),
    7: (-1.2529, 6.5565e-01, -2.0345e+01, 1.9805e+02, -1.1735e+03, 4.4587e+03, -1.0813e+04, 1.6132e+04, -1.3461e+04, 4.7988e+03),
    8: (3.0805, 8.709e-01, -3.1801e+00, -2.3892e+00, 6.9772e+01, -2.9457e+02, 6.4955e+02, -8.3399e+02, 5.9719e+02, -1.8902e+02),
    9: (-2.2649, 6.5716e-01, -5.3758e+00, 2.232e+01, -7.703e+01, 2.1035e+02, -3.8198e+02, 4.1604e+02, -2.4499e+02, 6.0135e+01),
    10: (-9.7978, -5.269e-03, -5.3854e+00, 2.2353e+01, -6.2261e+01, 1.2818e+02, -1.7799e+02, 1.5033e+02, -6.8565e+01, 1.288e+01),
    11: (-2.3312, -1.0185e+00, 1.4572e+00, -1.5148e+00, 1.1124e+00, -4.303e-01, -9.8435e-02, 1.9349e-01, -8.0562e-02, 1.1665e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11467380B2/embodiment-1")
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
