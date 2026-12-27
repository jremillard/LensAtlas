"""US12591115B2/embodiment-6: wide-angle lens, 5 elements, 2.39 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 500.0
STOP = 1
EPD = 2.39 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.125, None),  # 1: stop
    (1.26115, 0.386, (1.545, 56.1)),
    (3.3848, 0.177, None),
    (INF, 0.122, None),
    (-15.7126, 0.335, (1.697, 16.3)),  # 5
    (13.8464, 0.01, None),
    (INF, 0.066, None),
    (-4.5511, 0.533, (1.544, 56)),
    (-5.2999, 0.027, None),
    (1.95181, 0.292, (1.544, 56)),  # 10
    (6.8482, 0.178, None),
    (0.67212, 0.336, (1.544, 56)),
    (0.55929, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.312, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0, 2.29177699e-02, 2.91317426e-01, -8.20225532e+00, 1.00022473e+02, -6.13290442e+02, 2.0292513e+03, -3.47205118e+03, 2.41155279e+03, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 2.86457761e-01, -9.21743703e+00, 1.60152123e+02, -1.6616063e+03, 1.05660448e+04, -4.15767654e+04, 9.86317812e+04, -1.29223057e+05, 7.17912906e+04, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -7.17303078e-02, -3.29083025e+00, 2.35276127e+01, -9.83116341e+01, 2.28444142e+02, -2.83286751e+02, 1.44601707e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -7.16121682e-03, -4.92432918e-01, 6.13028888e-01, 6.09780114e-01, -6.615682e-01, -5.14751275e+00, 9.54597165e+00, -4.52577648e+00, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 5.03938273e-02, 1.52296027e+00, -1.19779317e+01, 4.45143623e+01, -9.44416633e+01, 1.21487516e+02, -9.4562649e+01, 4.14430227e+01, -7.97198406e+00, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.07365357e-01, -3.13348343e+00, 1.00639741e+01, -1.76692427e+01, 1.86721284e+01, -1.08819759e+01, 2.5137878e+00, 4.62950884e-01, -3.31945112e-01, 4.1464142e-02, 0.0, 0.0, 0.0),
    10: (0.0, 7.53787892e-01, -2.92473268e+00, 8.09745817e+00, -1.86189922e+01, 3.0468281e+01, -3.42101287e+01, 2.64089463e+01, -1.40906444e+01, 5.1820154e+00, -1.28979282e+00, 2.07659991e-01, -1.95420261e-02, 8.17554979e-04),
    11: (0.0, -9.38087773e-03, 3.72034991e+00, -1.41126949e+01, 2.7070496e+01, -3.31711322e+01, 2.80001017e+01, -1.6779818e+01, 7.19734318e+00, -2.19192931e+00, 4.62085855e-01, -6.40206966e-02, 5.23783148e-03, -1.91585561e-04),
    12: (-1.02093, -1.46086665e+00, 2.09911337e+00, -2.82764549e+00, 2.70096702e+00, -1.45583162e+00, 2.37855721e-01, 2.11406465e-01, -1.69097968e-01, 6.05518386e-02, -1.27668065e-02, 1.62193768e-03, -1.14775295e-04, 3.46138942e-06),
    13: (-1.00093, -1.4849289e+00, 2.09324929e+00, -2.47487401e+00, 2.11602637e+00, -1.2146858e+00, 4.33019444e-01, -7.204408e-02, -9.87455178e-03, 8.55138487e-03, -2.16180063e-03, 2.90339444e-04, -2.07736002e-05, 6.23458353e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 8, 4: 10, 5: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12591115B2/embodiment-6")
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
