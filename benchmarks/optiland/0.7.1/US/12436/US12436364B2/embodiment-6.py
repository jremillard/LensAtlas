"""US12436364B2/embodiment-6: telephoto lens, 4 elements, 16.45 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 16.45 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.466, None),  # 1: stop
    (9.2543, 0.965, (1.569, 56)),
    (71.4286, 0.065, None),
    (4.2563, 1.238, (1.544, 56)),
    (7.1702, 0.109, None),  # 5
    (5.4609, 0.845, (1.614, 25.6)),
    (2.229, 0.873, None),
    (3.5631, 0.565, (1.566, 37.4)),
    (5.9627, 0.59, None),
    (INF, 0.352, None),  # 10
    (INF, 12.912, (1.516, 64.1)),
    (INF, 0.51, None),
    (INF, 0.21, (1.516, 64.1)),
    (INF, 0.463, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    4: (-1.67556, 4.777993e-03, -3.424698e-04, 1.722485e-04, -6.169484e-05, 1.135825e-05, -1.126349e-06, 4.314174e-08, 0.0, 0.0, 0.0),
    5: (-5.54703, 1.446756e-02, -1.149401e-02, 9.425541e-03, -4.831956e-03, 1.454156e-03, -2.521044e-04, 2.200755e-05, -3.155478e-07, -8.985464e-08, 4.88001e-09),
    6: (-2.57136, -4.675965e-03, -8.828436e-03, 1.030619e-02, -5.846834e-03, 1.998016e-03, -4.237623e-04, 5.506934e-05, -4.115741e-06, 1.483177e-07, -1.334949e-09),
    7: (0.0, -3.647105e-02, 1.728773e-03, 2.2345e-03, -1.681366e-03, 5.417231e-04, -5.203193e-05, -1.933969e-05, 6.101319e-06, -5.303549e-07, 0.0),
    8: (0.0, -9.408339e-03, -1.487948e-03, -5.529327e-04, 6.229297e-04, -3.089006e-04, 1.025564e-04, -2.356995e-05, 3.321704e-06, -2.09057e-07, 0.0),
    9: (0.0, -5.227196e-04, -1.493339e-03, -1.03501e-03, 1.073378e-03, -5.792826e-04, 2.001801e-04, -4.446778e-05, 5.789844e-06, -3.34871e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436364B2/embodiment-6")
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
