"""US12287458B2/embodiment-5: camera lens, 5 elements, 31.04 mm, f/3.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 31.04 / 3.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (9.265, 2.218, (1.581, 40.9)),  # 1
    (33.86, 0.776, None),
    (-45.512, 1.351, (1.71, 16)),
    (10.438, 0.686, None),
    (INF, -0.157, None),  # 5: stop
    (61.961, 1.8, (1.669, 19.5)),
    (-10.51, 0.432, None),
    (7.724, 1.699, (1.66, 20.4)),
    (5.652, 0.951, None),
    (4.728, 0.75, (1.534, 56)),  # 10
    (4.641, 10.0, None),
    (INF, 0.56, (1.517, 64.2)),
    (INF, 10.213, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.21964, 1.6314e-05, -4.82e-06, -4.3278e-08, -6.7081e-09, -1.9842e-10, 1.4426e-12, 0.0),
    2: (21.005, -3.3548e-05, -2.4007e-07, 1.7001e-07, -6.0413e-08, 1.203e-09, 2.6136e-12, 0.0),
    3: (9.2273, -2.0618e-03, 2.4066e-04, -1.6711e-05, 7.25e-07, -1.7989e-08, 1.9551e-10, 0.0),
    4: (-2.4186, -3.6449e-03, 5.1488e-04, -4.3937e-05, 2.1899e-06, -5.6347e-08, 5.6462e-10, 0.0),
    6: (32.613, -4.5222e-05, 2.225e-04, -2.4224e-05, 1.2207e-06, -2.2822e-08, -1.0615e-10, 6.0281e-12),
    7: (-24.604, 1.6111e-04, 5.325e-06, -3.5172e-06, 5.2719e-07, -3.5473e-08, 1.2873e-09, -1.9048e-11),
    8: (-3.0373, 1.0567e-03, -1.498e-04, 1.7747e-05, -1.1147e-06, 3.8455e-08, -6.4037e-10, 2.0037e-12),
    9: (-9.6308, 2.4566e-03, -1.8032e-04, 2.5016e-05, -2.1225e-06, 1.0966e-07, -3.0137e-09, 2.4311e-11),
    10: (-5.5541, -5.958e-05, -2.0999e-04, 2.11e-05, -1.6721e-06, 9.0821e-08, -2.9994e-09, 3.7088e-11),
    11: (-2.3395, -2.1784e-03, 1.3461e-05, -1.4267e-06, 1.4847e-07, -6.6123e-09, -1.3762e-10, 9.9409e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12287458B2/embodiment-5")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
