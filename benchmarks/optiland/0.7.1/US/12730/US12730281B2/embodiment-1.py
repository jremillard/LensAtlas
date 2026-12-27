"""US12730281B2/embodiment-1: camera lens, 4 elements, 13.81 mm, f/2.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 13.81 / 2.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.4, None),  # 1
    (7.0103, 1.228, (1.806, 40.7)),
    (-6.2637, 0.362, None),
    (-4.9935, 0.3, (1.544, 56)),
    (29.916, 0.199, None),  # 5
    (INF, -0.045, None),  # 6: stop
    (18.6735, 0.29, (1.669, 19.5)),
    (3.7598, 0.6, None),
    (204.6246, 0.383, (1.534, 56)),
    (-7.9276, 0.268, None),  # 10
    (INF, 15.832, (1.697, 55.5)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.485, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-4.35589, -2.652405e-04, 1.6113259e-05, -9.5950369e-05, 3.2308574e-05, -4.7244191e-06, 1.3495235e-07, 3.4038227e-08, -3.2133944e-09, 7.1134565e-11, 0.0, 0.0),
    3: (-0.0368744, 9.9293651e-03, -1.4028009e-03, 7.8049987e-05, 4.3483635e-05, -1.7368608e-05, 3.0042081e-06, -2.7792819e-07, 1.3394433e-08, -2.7121642e-10, 0.0, 0.0),
    4: (-35.6796, 2.9750659e-02, -2.9030899e-02, 2.6429145e-02, -1.684059e-02, 7.2183118e-03, -2.118886e-03, 4.2710083e-04, -5.8015729e-05, 5.0648713e-06, -2.5620993e-07, 5.6995751e-09),
    5: (81.3082, 7.2630774e-02, -1.0780374e-01, 1.0515097e-01, -6.6108788e-02, 2.7538506e-02, -7.9470025e-03, 1.6300342e-03, -2.3674892e-04, 2.3300619e-05, -1.3920114e-06, 3.7888844e-08),
    7: (28.3431, -6.2932714e-03, -5.7794766e-02, 9.0710202e-02, -7.0315991e-02, 3.4407192e-02, -1.1471479e-02, 2.6719196e-03, -4.3068284e-04, 4.5865999e-05, -2.8991875e-06, 8.2144899e-08),
    8: (-4.7484, -3.1388162e-02, -1.0020397e-02, 4.322359e-02, -4.3415959e-02, 2.5690503e-02, -1.0146111e-02, 2.7772316e-03, -5.2545597e-04, 6.581704e-05, -4.9001736e-06, 1.6316551e-07),
    9: (96.9125, -1.4161964e-02, -4.1837686e-03, 6.3650063e-03, -3.9978395e-03, 1.5092315e-03, -3.2014462e-04, 3.3257042e-05, -5.6779975e-07, -1.1608561e-07, 0.0, 0.0),
    10: (2.38362, -1.7417218e-03, -4.3471931e-03, 5.9006929e-03, -4.2588406e-03, 1.9948431e-03, -5.7939437e-04, 1.0186401e-04, -9.7918281e-06, 3.8700799e-07, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-1")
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
