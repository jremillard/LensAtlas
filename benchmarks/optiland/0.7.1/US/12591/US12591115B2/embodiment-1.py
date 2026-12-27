"""US12591115B2/embodiment-1: wide-angle lens, 5 elements, 2.59 mm, f/1.99. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 2.59 / 1.99

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.44549, 0.43, (1.589, 61.2)),
    (4.4853, 0.189, None),
    (INF, 0.142, None),
    (-8.5398, 0.355, (1.68, 18.2)),  # 5
    (16.7664, 0.007, None),
    (INF, 0.063, None),
    (-5.7352, 0.538, (1.544, 56)),
    (-4.552, 0.081, None),
    (1.97847, 0.3, (1.544, 56)),  # 10
    (7.0684, 0.207, None),
    (0.69473, 0.32, (1.534, 56)),
    (0.53746, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.339, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, 3.01329264e-04, -1.89768359e-01, 2.90034661e+00, -2.13104736e+01, 8.17949878e+01, -1.73386936e+02, 1.88795743e+02, -8.17279053e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 9.64121972e-02, -3.38798475e+00, 3.56811823e+01, -2.17907511e+02, 7.47612845e+02, -1.33753757e+03, 7.90410075e+02, 8.39987035e+02, -1.04383493e+03, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -1.19717023e-01, -1.66830705e+00, 6.96618311e+00, -1.26243861e+01, -1.43134265e+01, 7.44842492e+01, -6.59871823e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 2.25185774e-02, -2.24456299e-01, -2.86011026e+00, 1.7742266e+01, -4.4767258e+01, 5.67140433e+01, -3.5217579e+01, 8.48873421e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 4.96543959e-02, 9.79583591e-01, -1.01734859e+01, 4.5303315e+01, -1.09706317e+02, 1.56240972e+02, -1.31632642e+02, 6.12672962e+01, -1.22851683e+01, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.91169303e-01, -4.1102858e+00, 1.62156929e+01, -3.96305911e+01, 6.71178102e+01, -7.89383076e+01, 6.33730516e+01, -3.3041577e+01, 1.00169255e+01, -1.33150647e+00, 0.0, 0.0, 0.0),
    10: (0.0, 7.4326083e-01, -2.84602591e+00, 8.00863482e+00, -1.89592446e+01, 3.1662919e+01, -3.59533607e+01, 2.79165772e+01, -1.49399986e+01, 5.50318556e+00, -1.37089135e+00, 2.20798489e-01, -2.07782441e-02, 8.68960183e-04),
    11: (0.0, -3.50407732e-04, 3.86843466e+00, -1.4963997e+01, 2.91763833e+01, -3.63172103e+01, 3.1139909e+01, -1.89605673e+01, 8.26566421e+00, -2.559129e+00, 5.48561507e-01, -7.72840573e-02, 6.42948394e-03, -2.39110307e-04),
    12: (-1.01133, -1.55850384e+00, 2.34007594e+00, -3.1203221e+00, 2.91017275e+00, -1.56810786e+00, 3.089754e-01, 1.61494822e-01, -1.42876965e-01, 5.15482803e-02, -1.08092061e-02, 1.36333155e-03, -9.60136195e-05, 2.89727751e-06),
    13: (-0.999182, -1.7165694e+00, 2.68669889e+00, -3.52290853e+00, 3.43342714e+00, -2.39558784e+00, 1.18409947e+00, -4.08658779e-01, 9.53528012e-02, -1.39591629e-02, 1.01536248e-03, 1.45243083e-05, -8.04855956e-06, 4.12067342e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591115B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
