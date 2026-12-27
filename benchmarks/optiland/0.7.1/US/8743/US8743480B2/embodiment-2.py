"""US8743480B2/embodiment-2: wide-angle lens, 5 elements, 1.37 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.37 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.814, 0.402, (1.544, 55.9)),  # 1
    (-1.199, 0.174, None),
    (-2.494, 0.354, (1.544, 55.9)),
    (-2.89, -0.008, None),
    (INF, 0.074, None),  # 5: stop
    (-38.715, 0.626, (1.535, 56.3)),
    (-0.553, 0.233, None),
    (-0.279, 0.206, (1.64, 23.3)),
    (-0.775, 0.072, None),
    (0.459, 0.406, (1.535, 56.3)),  # 10
    (0.995, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-19.993, 1.2251e-01, -6.0422e-02, -3.7085e-03, 4.6146e-02, -2.7574e-02, 6.4816e-03, 0.0),
    2: (-15.423, 2.1088e-01, -4.321e-01, 8.455e-01, -1.0589e+00, 8.0556e-01, -2.428e-01, 0.0),
    3: (-7.64, 7.3291e-01, -8.5315e+00, 4.9375e+01, -1.5335e+02, 1.8703e+02, 1.8078e-06, 0.0),
    4: (-20.0, -9.7557e-01, 3.5653e+00, -4.7098e+01, 2.1923e+02, 1.9727e+02, -1.8065e-08, 0.0),
    6: (-1.0, -1.52e+00, 3.8401e+00, -1.2602e+02, 9.8045e+02, -3.3211e+03, 5.7411e+03, 0.0),
    7: (-7.2804, -4.3029e+00, 1.9927e+01, -7.5031e+01, 1.4358e+02, -1.143e+02, -8.3588e+00, 0.0),
    8: (-3.1047, -4.447e+00, 3.8595e+01, -1.6027e+02, 3.6889e+02, -4.2661e+02, 1.6291e+02, 1.6291e-01),
    9: (-0.47538, -1.2734e+00, 1.4567e+01, -4.5553e+01, 8.0284e+01, -7.721e+01, 3.1055e+01, 1.0333e-01),
    10: (-6.3024, 1.7484e-02, -9.3319e-01, 2.241e+00, -3.1247e+00, 2.461e+00, -9.9628e-01, 0.0),
    11: (-0.62583, -3.9906e-01, -5.2273e-01, 1.7233e+00, -2.3485e+00, 1.7007e+00, -6.5048e-01, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8743480B2/embodiment-2")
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
