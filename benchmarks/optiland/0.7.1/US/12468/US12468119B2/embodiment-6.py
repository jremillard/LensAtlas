"""US12468119B2/embodiment-6: wide-angle lens, 5 elements, 2.62 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.62 / 1.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.051, None),  # 1: stop
    (2.7751, 0.767, (1.544, 56)),
    (-9.0909, 0.109, None),
    (INF, 0.11, None),
    (6.2663, 0.202, (1.686, 18.4)),  # 5
    (3.8626, 0.205, None),
    (-3.6127, 0.55, (1.544, 56)),
    (8.3333, 0.05, None),
    (1.0423, 0.456, (1.562, 44.6)),
    (1.8271, 0.229, None),  # 10
    (0.6399, 0.39, (1.544, 56)),
    (0.6075, 0.6, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.255, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (1.86359, -6.785125958e-02, 2.325515939e-01, -1.803816663e+00, 6.106052619e+00, -1.017955028e+01, 6.563729306e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (25.3072, -1.639767178e-01, -1.128992947e-01, 9.983580908e-01, -4.207278074e+00, 9.64884297e+00, -1.119953951e+01, 5.120754572e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (14.9723, -2.646762838e-01, -6.775102296e-01, 2.337281356e+00, -5.000221485e+00, 6.183689218e+00, -3.215609985e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-19.5152, 3.794630938e-06, -9.287012168e-01, 3.260587386e+00, -7.463748149e+00, 1.130506405e+01, -1.101730944e+01, 6.338417968e+00, -1.646708915e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.658741276e-01, -1.281360984e+00, 5.637212702e+00, -1.810684895e+01, 4.10501285e+01, -6.401422229e+01, 6.587493724e+01, -4.209580271e+01, 1.503071811e+01, -2.286694254e+00, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -7.927161656e-01, 2.701307257e+00, -1.001762299e+01, 2.243911338e+01, -2.925968499e+01, 2.074884766e+01, -4.687910529e+00, -3.785923399e+00, 2.979908026e+00, -6.330372978e-01, 0.0, 0.0, 0.0, 0.0),
    9: (-6.27005, -3.585072808e-01, 4.398006931e+00, -2.05831515e+01, 6.234881473e+01, -1.353784549e+02, 2.129392443e+02, -2.424472858e+02, 1.991082308e+02, -1.167229499e+02, 4.769359216e+01, -1.29352473e+01, 2.099072289e+00, -1.546646857e-01, 0.0),
    10: (0.0, -1.352067857e+00, 6.977122593e+00, -1.899110803e+01, 3.467878858e+01, -4.953997022e+01, 5.833674718e+01, -5.567759309e+01, 4.131674327e+01, -2.295060902e+01, 9.236854837e+00, -2.59530227e+00, 4.808011983e-01, -5.265457248e-02, 2.578683537e-03),
    11: (-3.54866, -7.562803142e-01, 9.852917132e-01, -6.268337919e-01, -2.646850697e-01, 2.130580404e-01, 7.478559878e-01, -1.217319752e+00, 8.8198569e-01, -3.842032403e-01, 1.088881997e-01, -2.035160265e-02, 2.431239456e-03, -1.687886795e-04, 5.192396158e-06),
    12: (-2.19386, -7.139410542e-01, 1.164093891e+00, -1.397500862e+00, 1.136053438e+00, -6.263783372e-01, 2.393986106e-01, -6.37282782e-02, 1.148037642e-02, -1.25687743e-03, 4.628354185e-05, 7.983031448e-06, -1.344047841e-06, 8.507406108e-08, -2.088070344e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12468119B2/embodiment-6")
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
