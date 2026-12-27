"""US10656380B2/embodiment-6: wide-angle lens, 7 elements, 1.4 mm, f/1.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.4 / 1.98

ROWS = [  # radius, thickness, (index, Abbe number)
    (94.518, 0.327, (1.669, 19.5)),  # 1
    (-17.459, 0.303, None),
    (INF, 0.012, None),  # 3: stop
    (70.883, 0.365, (1.544, 55.9)),
    (-1.652, 0.042, None),  # 5
    (-5.692, 0.2, (1.669, 19.5)),
    (-12.142, 0.054, None),
    (-7.38, 0.312, (1.544, 55.9)),
    (0.617, 0.035, None),
    (0.66, 0.564, (1.544, 55.9)),  # 10
    (-0.607, 0.035, None),
    (-0.386, 0.2, (1.669, 19.5)),
    (-0.65, 0.035, None),
    (0.315, 0.25, (1.544, 55.9)),
    (0.25, 0.55, None),  # 15
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.128, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-90.0, 7.4749e-02, 6.0276e-05, -1.6698e-02, 6.4962e-03, 0.0, 0.0, 0.0),
    2: (-3.1437, 1.4503e-01, -6.9494e-02, 6.577e-04, 1.2796e-02, 0.0, 0.0, 0.0),
    4: (-1.0, -5.2002e-02, -4.5487e+00, 3.9188e+01, -1.5435e+02, 0.0, 0.0, 0.0),
    5: (-1.0059, -5.8238e-01, -3.9691e+00, 1.3254e+01, -2.5306e+01, 0.0, 0.0, 0.0),
    6: (-1.0, -2.6434e-01, -2.3771e+00, -1.1961e+01, 6.0261e+01, -1.0799e+02, 0.0, 0.0),
    7: (-1.0, -7.5895e-02, 5.527e-01, -8.3495e+00, 1.8397e+01, -1.2869e+01, 0.0, 0.0),
    8: (-10.0, -9.3623e-01, 2.4385e+00, -4.9369e+00, 7.1266e+00, -3.9218e+00, 2.2838e-01, 0.0),
    9: (-40.0, -5.5935e-01, 3.8225e-02, 3.891e+00, -2.7305e+01, 7.5252e+01, -9.512e+01, 4.5098e+01),
    10: (-34.298, -9.8183e-01, 6.8249e-01, 1.3035e+00, -8.4364e-01, -1.588e+00, 1.0926e+00, 0.0),
    11: (-2.2141, -9.2628e-01, 3.5771e+00, -1.3638e+01, 3.2077e+01, -3.7264e+01, 2.071e+01, -4.4645e+00),
    12: (-11.6, 5.7505e-01, 1.6167e+00, -7.1985e+00, 1.073e+01, -8.2797e+00, 3.2329e+00, -4.9873e-01),
    13: (-8.8769, 2.1744e+00, -4.2893e+00, 4.3675e+00, -2.6519e+00, 9.4434e-01, -1.7964e-01, 1.3904e-02),
    14: (-8.3128, 4.4082e-01, -9.1383e-01, 3.342e-01, 1.4081e-01, -1.2814e-01, 3.2381e-02, -2.8357e-03),
    15: (-4.028, 2.5885e-01, -7.4047e-01, 6.8697e-01, -3.554e-01, 1.0304e-01, -1.5324e-02, 9.0145e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10656380B2/embodiment-6")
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
