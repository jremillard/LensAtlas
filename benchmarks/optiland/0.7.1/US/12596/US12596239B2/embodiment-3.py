"""US12596239B2/embodiment-3: wide-angle lens, 4 elements, 1.08 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.08 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (-4.558, 0.252, (1.544, 55.9)),  # 1
    (1.323, 0.211, None),
    (INF, 0.189, None),  # 3: stop
    (-1.285, 0.462, (1.544, 55.9)),
    (-1.523, 0.008, None),  # 5
    (INF, 0.139, None),
    (0.734, 1.137, (1.544, 55.9)),
    (-0.488, 0.075, None),
    (-0.311, 0.25, (1.686, 18.4)),
    (-0.609, 0.43, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (13.62, 1.9094e+00, -8.8997e+00, 6.6353e+01, -4.2811e+02, 1.929e+03, -5.5627e+03, 9.6952e+03, -9.2168e+03, 3.63e+03),
    2: (0.0, 2.1577e+00, 4.5063e+01, -1.5347e+03, 3.0562e+04, -3.8177e+05, 3.0709e+06, -1.5281e+07, 4.2755e+07, -5.1128e+07),
    4: (0.0, -3.0374e-01, 3.3218e+00, -1.3304e+02, 2.8676e+03, -4.1311e+04, 3.7402e+05, -2.0483e+06, 6.2177e+06, -8.0669e+06),
    5: (0.0, -2.1792e+00, 3.6854e+00, 9.1385e+01, -1.6484e+03, 1.3509e+04, -6.4315e+04, 1.8081e+05, -2.7856e+05, 1.8131e+05),
    7: (-10.34, 1.0209e+00, -7.7973e+00, 4.5118e+01, -1.862e+02, 5.2096e+02, -9.5562e+02, 1.0953e+03, -7.0767e+02, 1.9605e+02),
    8: (-6.3167, -2.1911e+00, 2.5205e+01, -1.8787e+02, 8.4945e+02, -2.4067e+03, 4.3212e+03, -4.7873e+03, 2.9903e+03, -8.0563e+02),
    9: (-2.6175, 1.2995e-01, 8.7626e+00, -9.1224e+01, 4.7853e+02, -1.4862e+03, 2.8558e+03, -3.3608e+03, 2.2344e+03, -6.4575e+02),
    10: (-1.1672, 2.0493e+00, -4.2529e+00, 9.2188e+00, -1.1944e+01, 1.212e+01, -2.8694e+01, 5.2739e+01, -4.3331e+01, 1.2614e+01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12596239B2/embodiment-3")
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
