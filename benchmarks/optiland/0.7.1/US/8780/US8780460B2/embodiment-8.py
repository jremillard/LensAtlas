"""US8780460B2/embodiment-8: miniature camera lens, 5 elements, 2 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.009, None),  # 1: stop
    (1.195, 0.331, (1.535, 56.3)),
    (3.21, 0.085, None),
    (1.318, 0.208, (1.633, 23.4)),
    (1.462, 0.134, None),  # 5
    (-2.464, 0.437, (1.535, 56.3)),
    (-1.356, 0.07, None),
    (-1.432, 0.19, (1.633, 23.4)),
    (-1.142, 0.035, None),
    (1.305, 0.474, (1.583, 30.2)),  # 10
    (0.669, 0.4, None),
    (INF, 0.1, (1.517, 64.2)),
    (INF, 0.236, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.31771, -8.358e-02, -2.8335e-01, -7.5472e-01, 1.5454e-01, -2.8493e+01, -1.4193e+00, 0.0),
    3: (-50.388, -1.1549e+00, 5.0953e-01, -7.9828e+00, 2.128e+01, 1.8624e+00, -1.1655e+02, 0.0),
    4: (-5.5945, -1.3222e+00, -2.1261e+00, -8.8093e+00, 4.1476e+01, -3.5077e+01, -2.4907e+01, 0.0),
    5: (0.011154, -4.8758e-01, -3.7912e+00, 6.3651e+00, 1.0467e+01, -6.6047e+01, 9.2779e+01, 0.0),
    6: (-3.5226, -9.7809e-02, -8.2686e-01, 2.7721e+00, -9.2456e+00, 1.0783e+01, 6.7946e+01, -1.0506e+02),
    7: (0.88884, -1.3789e+00, 1.3752e+00, 3.6148e+00, -7.6936e+00, 2.3264e+00, 1.0538e+01, 0.0),
    8: (-30.808, -4.7852e-01, -1.3696e-01, 5.7212e+00, -2.1342e+01, 3.4446e+01, -3.1398e+01, 1.7055e+00),
    9: (-6.3221, 3.2248e-01, 1.4318e+00, -5.4056e+00, 8.9011e+00, -8.3328e+00, 3.7616e+00, -3.8981e-01),
    10: (-7.1295, -1.617e+00, 4.4003e+00, -8.0201e+00, 1.05e+01, -8.8558e+00, 4.2084e+00, -8.9392e-01),
    11: (-4.8749, -6.9456e-01, 1.3147e+00, -1.9642e+00, 1.9847e+00, -1.3001e+00, 4.9119e-01, -8.0482e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8780460B2/embodiment-8")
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
