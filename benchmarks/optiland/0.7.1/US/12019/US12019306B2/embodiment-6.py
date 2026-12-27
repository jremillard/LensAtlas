"""US12019306B2/embodiment-6: wide-angle lens, 6 elements, 2.16 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.16 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-3.2191, 0.35, (1.545, 56.1)),  # 1
    (3.2355, 0.265, None),
    (1.8343, 0.472, (1.614, 25.6)),
    (4.1239, 0.363, None),
    (INF, -0.037, None),  # 5: stop
    (3.2578, 1.0, (1.544, 56)),
    (-2.1267, -0.152, None),
    (INF, 0.297, None),
    (-3.3635, 0.269, (1.669, 19.5)),
    (-11.1647, 0.435, None),  # 10
    (INF, -0.121, None),
    (-76.0887, 0.855, (1.544, 56)),
    (-1.6168, 0.066, None),
    (1.7014, 0.704, (1.639, 23.5)),
    (0.9354, 0.8, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.161, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.0, 3.05512185e-01, -3.72746101e-01, 3.91153991e-01, -3.13356352e-01, 1.84219318e-01, -7.71238522e-02, 2.21930013e-02, -4.15152215e-03, 4.53194881e-04, -2.1859866e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 3.05142815e-01, -2.98088489e-01, -1.74997559e-01, 1.59825223e+00, -3.33103819e+00, 3.86588402e+00, -2.61409567e+00, 9.45455072e-01, -1.40437386e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 1.59471468e-02, -2.59907233e-02, 3.12585429e-01, -8.35722426e-01, 2.40306195e+00, -4.70653706e+00, 5.60131619e+00, -3.63786009e+00, 9.52452369e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (2.96538, 1.45466926e-01, 1.30225913e-01, -3.74651656e-02, 1.37332856e+00, -6.02047696e+00, 1.52004243e+01, -1.97413068e+01, 9.11723061e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.71347, 5.1133131e-02, 3.92944817e-01, -4.70161622e+00, 3.44521182e+01, -1.60566534e+02, 4.48145781e+02, -6.88427787e+02, 4.44102535e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-0.573385, -1.21728765e-01, -5.36204105e-01, 1.7614943e+00, -2.49304376e+00, -1.56987556e+00, 9.08583767e+00, -1.08845877e+01, 4.5215322e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.86235363e-01, -1.32241795e+00, 5.71223797e+00, -1.72929512e+01, 4.6332363e+01, -9.54762749e+01, 1.26860302e+02, -9.48028766e+01, 3.0129895e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, 9.64245965e-02, -1.81092425e+00, 7.19646616e+00, -2.06100426e+01, 4.53052522e+01, -7.25918796e+01, 8.16322792e+01, -6.21668351e+01, 3.03052865e+01, -8.4553655e+00, 1.01384362e+00, 0.0, 0.0, 0.0),
    12: (0.0, 4.50714303e-01, -1.12569897e+00, 2.21554089e+00, -3.61608843e+00, 4.59969636e+00, -4.37258745e+00, 3.04050559e+00, -1.52091127e+00, 5.3469094e-01, -1.26998803e-01, 1.89767171e-02, -1.54638376e-03, 4.75905995e-05, 0.0),
    13: (-1.0, 3.09254904e-01, -6.00972402e-01, 1.59150577e+00, -2.82344345e+00, 3.19342086e+00, -2.41043472e+00, 1.24730333e+00, -4.44080312e-01, 1.06527658e-01, -1.6280403e-02, 1.39495156e-03, -4.66149476e-05, 2.31619333e-08, -9.18292668e-08),
    14: (-1.0, -1.32478227e-01, -4.43417105e-01, 1.51344984e+00, -2.7710974e+00, 3.36150465e+00, -2.86030423e+00, 1.73611089e+00, -7.49857952e-01, 2.26714759e-01, -4.63968407e-02, 6.02002797e-03, -4.26955215e-04, 9.33771364e-06, 3.61349874e-07),
    15: (-1.0, -5.23402052e-01, 5.34532863e-01, -4.8217784e-01, 3.3702829e-01, -1.77645777e-01, 6.9998327e-02, -2.04999961e-02, 4.42430109e-03, -6.92687805e-04, 7.63874931e-05, -5.61106925e-06, 2.44848897e-07, -4.66608431e-09, -9.10422093e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 6: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12019306B2/embodiment-6")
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
