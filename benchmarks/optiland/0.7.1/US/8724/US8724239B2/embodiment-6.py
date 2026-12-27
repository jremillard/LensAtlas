"""US8724239B2/embodiment-6: wide-angle lens, 3 elements, 0.91 mm, f/2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.91 / 2.82

ROWS = [  # radius, thickness, (index, Abbe number)
    (-23.618328, 0.278, (1.514, 56.8)),  # 1
    (0.619045, 0.496, None),
    (INF, -0.016, None),  # 3: stop
    (0.805924, 0.658, (1.544, 55.9)),
    (-0.404621, 0.05, None),  # 5
    (-10.601055, 0.24, (1.64, 23.3)),
    (0.829271, 0.5, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, 1.23639e+00, -2.79019e+00, 2.80701e+00, -8.31577e-01, -7.47033e-01),
    2: (-0.678302, 2.87232e+00, 1.65699e+01, -1.24837e+02, 4.62525e+02, 0.0),
    4: (-36.3547, 6.97424e+00, -1.14304e+02, 1.10923e+03, -5.31099e+03, 0.0),
    5: (-0.781998, 2.10549e+00, -2.44078e+01, 1.36839e+02, -3.80096e+02, 0.0),
    6: (77.7173, -1.42938e+00, -1.93794e+01, 9.44129e+01, -3.53991e+02, -6.28832e+02),
    7: (-0.30742, -2.97834e+00, 6.04822e+00, -1.38822e+01, 1.06431e+01, 1.1457e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8724239B2/embodiment-6")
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
