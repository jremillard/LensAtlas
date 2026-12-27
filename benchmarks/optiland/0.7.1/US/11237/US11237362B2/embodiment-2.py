"""US11237362B2/embodiment-2: wide-angle lens, 4 elements, 1.05 mm, f/2.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.05 / 2.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (-40.523, 0.294, (1.544, 56)),  # 1
    (1.039, 0.201, None),
    (INF, 0.147, None),  # 3: stop
    (-1.516, 0.542, (1.55, 53)),
    (-1.855, -0.012, None),  # 5
    (INF, 0.118, None),
    (0.734, 1.183, (1.544, 56)),
    (-0.432, 0.076, None),
    (-0.283, 0.25, (1.686, 18.4)),
    (-0.556, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.449, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-99.0, 1.5453e+00, -6.4838e+00, 4.9635e+01, -3.4513e+02, 1.7558e+03, -5.9046e+03, 1.2338e+04, -1.4411e+04, 7.1588e+03),
    2: (0.0, 3.455e+00, -5.4939e+01, 3.1992e+03, -1.0104e+05, 1.8786e+06, -2.0746e+07, 1.3339e+08, -4.5518e+08, 6.2896e+08),
    4: (0.0, 6.8345e-02, 1.5537e+01, -6.2151e+02, 1.6921e+04, -2.851e+05, 3.0024e+06, -1.9252e+07, 6.8572e+07, -1.0408e+08),
    5: (0.0, -2.5986e+00, 1.7034e+01, -1.1548e+02, 6.558e+02, -3.0472e+03, 1.0901e+04, -2.6827e+04, 3.8979e+04, -2.5032e+04),
    7: (-9.7192, 4.7729e-01, -2.091e+00, 1.0218e+01, -3.7599e+01, 9.1515e+01, -1.3933e+02, 1.2706e+02, -6.2966e+01, 1.2764e+01),
    8: (-4.114, -6.3383e-01, 2.3988e+00, -1.4979e+01, 7.3121e+01, -2.1516e+02, 3.7948e+02, -3.8815e+02, 2.0981e+02, -4.5954e+01),
    9: (-2.5207, 1.4811e-01, 1.0331e+00, -7.2017e+00, 3.6207e+01, -1.2578e+02, 2.7166e+02, -3.4121e+02, 2.2682e+02, -6.1648e+01),
    10: (-1.1411, 2.2202e+00, -6.2857e+00, 2.2989e+01, -6.3502e+01, 1.1651e+02, -1.3646e+02, 9.5037e+01, -3.3967e+01, 4.2355e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11237362B2/embodiment-2")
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
