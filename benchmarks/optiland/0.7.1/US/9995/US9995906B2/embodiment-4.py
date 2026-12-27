"""US9995906B2/embodiment-4: miniature camera lens, 4 elements, 1.051 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.051 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.669810073, 0.191, (1.573, 38.2)),  # 1
    (-1.694569849, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (2.12676876, 0.358, (1.544, 55.96)),
    (-0.629688021, 0.123, None),  # 5
    (-0.201258481, 0.175, (1.642, 22.46)),
    (-0.314767591, 0.05, None),
    (0.727110794, 0.232, (1.544, 55.96)),
    (1.154880289, 0.182, None),
    (INF, 0.21, (1.517, 64.13)),  # 10
    (INF, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-49.15802, -5.738999e-01, -1.336095e+01, 4.039581e+02, -6.466776e+03, 5.593787e+04, -2.761722e+05, 7.245452e+05, -7.701193e+05, 1.874252e+01),
    2: (-31.12067, -1.037602e+00, -2.393805e+01, 5.903342e+02, -7.087801e+03, 2.494263e+04, 2.17447e+05, -2.134561e+06, 5.176547e+06, 0.0),
    4: (12.10931, -1.459797e+00, -3.406822e+00, -2.867812e+01, -1.114307e+04, 3.389577e+05, -4.762853e+06, 2.912419e+07, -5.535295e+07, 0.0),
    5: (-3.504745, -4.235469e+00, 3.071676e+01, -1.149171e+03, 1.433968e+04, -6.733885e+04, 1.973338e+04, 5.267012e+05, -1.326747e+05, 0.0),
    6: (-1.234304, 5.129088e+00, -4.614026e+01, -5.644366e+02, 2.199845e+04, -2.305958e+05, 1.179372e+06, -3.006163e+06, 3.050941e+06, 0.0),
    7: (-1.268723, 4.997554e+00, -5.391304e+01, 4.539269e+02, -2.161409e+03, 1.03497e+04, -5.467184e+04, 1.681686e+05, -1.9066e+05, 0.0),
    8: (0.4151791, 1.443201e+00, -6.331091e+01, 7.004725e+02, -4.961567e+03, 2.270568e+04, -6.705898e+04, 1.168351e+05, -9.146103e+04, 0.0),
    9: (-9.623508, 7.194431e-01, -9.09654e+00, 7.066999e+01, -3.763093e+02, 1.099762e+03, -1.70077e+03, 1.259258e+03, -3.228384e+02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9995906B2/embodiment-4")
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
