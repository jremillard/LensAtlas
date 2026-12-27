"""US10036873B2/embodiment-3: wide-angle lens, 6 elements, 2.41 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.41 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (99.075, 0.295, (1.544, 55.9)),  # 1
    (-14.593, 0.124, None),
    (2.141, 0.3, (1.66, 20.4)),
    (2.037, 0.11, None),
    (INF, 0.091, None),  # 5: stop
    (11.46, 0.514, (1.544, 55.9)),
    (-1.31, 0.03, None),
    (-3.187, 0.27, (1.66, 20.4)),
    (-100.0, 0.337, None),
    (-1.194, 0.88, (1.544, 55.9)),  # 10
    (-0.65, 0.04, None),
    (1.881, 0.499, (1.633, 23.4)),
    (0.723, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.449, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (90.0, 2.1666e-01, -2.6069e-01, 4.5101e-01, -7.0644e-01, 6.6988e-01, -3.5426e-01, 7.8407e-02),
    2: (-90.0, 5.0885e-01, -1.0855e+00, 2.2273e+00, -4.0349e+00, 4.5116e+00, -2.7107e+00, 6.7888e-01),
    3: (4.7589, 1.9857e-01, -1.374e+00, 5.0441e+00, -1.6729e+01, 3.2744e+01, -3.3336e+01, 1.3949e+01),
    4: (-25.682, 4.1019e-01, -1.3974e+00, 3.9342e+00, -1.5169e+00, -4.685e+01, 1.8173e+02, -1.9439e+02),
    6: (-13.651, -1.9968e-03, -6.2848e-02, -1.7559e+00, 1.6342e+01, -7.5981e+01, 1.6702e+02, -1.2797e+02),
    7: (-0.26979, 1.9273e-01, -3.8815e+00, 2.3151e+01, -9.3359e+01, 2.2541e+02, -2.9906e+02, 1.6987e+02),
    8: (-6.6605, -9.7498e-02, -2.0956e+00, 7.7468e+00, -1.9571e+01, 2.6479e+01, -1.6551e+01, 5.2671e+00),
    9: (-24.486, -1.6623e-01, -1.0534e-01, 8.7608e-02, 2.792e-01, -7.9597e-01, 7.5299e-01, -1.9558e-01),
    10: (-0.58286, -7.0786e-02, 3.9143e-01, -2.4296e+00, 6.5122e+00, -8.1916e+00, 5.0788e+00, -1.2416e+00),
    11: (-3.2563, -4.2264e-01, 3.1097e-01, 1.1304e-01, -8.3211e-01, 1.0172e+00, -4.9806e-01, 8.7997e-02),
    12: (-0.17261, -2.0252e-01, 9.4968e-02, -7.0732e-02, 4.4653e-02, -1.7928e-02, 3.7139e-03, -3.0111e-04),
    13: (-5.0411, -5.8533e-02, 6.4653e-03, 4.3739e-03, -2.4599e-03, 5.2753e-04, -5.5998e-05, 2.5455e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10036873B2/embodiment-3")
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
