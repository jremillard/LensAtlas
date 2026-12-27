"""US12422650B2/embodiment-10: miniature camera lens, 5 elements, 2.19 mm, f/2.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.19 / 2.32

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.8367, 1.05, (1.744, 44.8)),  # 1
    (-1.5288, 0.114, None),
    (INF, 0.01, None),  # 3: stop
    (INF, 2.0, (1.945, 17.9)),
    (INF, 0.01, None),  # 5
    (INF, 0.12, None),
    (2.2604, 0.866, (1.544, 56)),
    (-2.5233, -0.26, None),
    (INF, 0.35, None),
    (-14.6201, 0.23, (1.698, 14.5)),  # 10
    (2.2799, 0.3, None),
    (-1.2458, 0.243, (1.587, 28.3)),
    (-4.0202, 0.09, None),
    (0.4805, 0.32, (1.543, 56.5)),
    (0.6106, 0.34, None),  # 15
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.215, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (2.21233, -8.0949195e-03, 3.9176838e-01, -2.5098725e+00, 1.0172328e+01, -2.4300754e+01, 3.4001643e+01, -2.5547691e+01, 7.9582545e+00, 0.0, 0.0, 0.0),
    2: (1.85713, 1.171282e-01, -2.3095483e-01, 2.3245878e+00, -9.9221035e+00, 2.5014096e+01, -3.5447038e+01, 2.6327975e+01, -7.6774605e+00, 0.0, 0.0, 0.0),
    7: (1.11936, 7.421929e-02, -4.4973169e-03, -2.8166086e-01, 7.7961971e-01, -1.0582072e+00, 7.7265051e-01, -2.8660688e-01, 3.6384434e-02, 0.0, 0.0, 0.0),
    8: (2.77746, 2.984325e-01, 6.006038e-01, -8.2762339e+00, 2.7383357e+01, -4.6486398e+01, 4.590682e+01, -2.675782e+01, 8.5763935e+00, -1.1694326e+00, 0.0, 0.0),
    10: (-89.9936, -8.4938603e-01, 8.0124772e+00, -4.0681814e+01, 1.1236402e+02, -1.8351957e+02, 1.8364619e+02, -1.1118585e+02, 3.7558648e+01, -5.4515225e+00, 0.0, 0.0),
    11: (-89.9971, -5.1211879e-01, 4.4257838e+00, -1.7294396e+01, 3.5554835e+01, -4.0981656e+01, 2.6537993e+01, -9.0129334e+00, 1.2535027e+00, 0.0, 0.0, 0.0),
    12: (-16.1931, 1.3991426e+00, -1.4814984e+01, 7.6262832e+01, -2.2686375e+02, 4.1348833e+02, -4.6993977e+02, 3.2667627e+02, -1.27769e+02, 2.1624084e+01, 0.0, 0.0),
    13: (-5.09754, 8.0873437e-01, -1.2171549e+01, 6.0764332e+01, -1.7170175e+02, 3.039738e+02, -3.4434719e+02, 2.4346694e+02, -9.7890831e+01, 1.7082055e+01, 0.0, 0.0),
    14: (-4.25394, 1.3406284e+00, -1.3130249e+01, 6.4027644e+01, -2.238208e+02, 5.4932704e+02, -9.6031479e+02, 1.2003692e+03, -1.0482408e+03, 6.0314771e+02, -2.0341577e+02, 3.0166896e+01),
    15: (-4.91813, 3.2477064e-01, -1.2043302e+00, -5.1713923e-01, 4.4380184e+00, -6.7660447e+00, 5.5643758e+00, -2.8528206e+00, 9.4049785e-01, -1.871334e-01, 1.7014881e-02, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 7, 3: 10, 4: 12, 5: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12422650B2/embodiment-10")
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
