"""US9638894B2/embodiment-6: miniature camera lens, 5 elements, 4.48 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.48 / 2.35

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.695, 0.776, (1.544, 55.9)),  # 1
    (8.142, 0.045, None),
    (INF, 0.042, None),  # 3: stop
    (5.271, 0.25, (1.639, 23.5)),
    (2.567, 0.357, None),  # 5
    (8.689, 0.538, (1.544, 55.9)),
    (-40.96, 0.609, None),
    (94.203, 0.914, (1.639, 23.5)),
    (10.988, 0.076, None),
    (2.359, 0.724, (1.583, 30.2)),  # 10
    (1.718, 0.5, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.084239, 4.4119e-03, -2.2134e-02, 6.4054e-02, -9.2433e-02, 6.3941e-02, -1.8531e-02, 0.0),
    2: (-90.0, -1.3468e-01, 2.6817e-01, -3.4236e-01, 3.0434e-01, -1.9021e-01, 5.5969e-02, 0.0),
    4: (-62.7, -2.0649e-01, 4.4443e-01, -5.2307e-01, 4.8927e-01, -3.8354e-01, 1.6029e-01, 0.0),
    5: (-12.25, -5.2957e-02, 2.4162e-01, -2.2432e-01, 1.6029e-01, -1.1533e-01, 5.9404e-02, 0.0),
    6: (-1.0, -7.7682e-02, -1.6428e-02, 1.18e-01, -2.8951e-01, 2.8995e-01, -1.2062e-01, 0.0),
    7: (0.0, -5.8847e-02, -3.2213e-02, 2.8062e-02, -2.4243e-02, -3.8925e-03, 1.3387e-02, -5.5571e-03),
    8: (-68.947, 1.4269e-02, -8.7209e-02, 8.9279e-02, -8.4269e-02, 4.8303e-02, -1.9065e-02, 3.4001e-03),
    9: (-18.056, -1.2976e-01, 9.4054e-02, -4.1256e-02, 9.4862e-03, -1.0772e-03, 4.8186e-05, 0.0),
    10: (-2.0379, -3.0757e-01, 1.3831e-01, -3.0774e-02, 3.7689e-03, -2.4164e-04, 6.2844e-06, 4.7562e-10),
    11: (-1.0375, -1.8962e-01, 7.8151e-02, -2.439e-02, 4.9549e-03, -5.9651e-04, 3.8427e-05, -1.0211e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9638894B2/embodiment-6")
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
