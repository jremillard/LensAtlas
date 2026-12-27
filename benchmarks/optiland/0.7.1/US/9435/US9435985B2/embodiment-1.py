"""US9435985B2/embodiment-1: wide-angle lens, 5 elements, 2.47 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.47 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.966, 0.3, (1.639, 23.5)),  # 1
    (3.815, 0.529, None),
    (INF, 0.065, None),  # 3: stop
    (5.33, 0.55, (1.544, 55.9)),
    (-2.139, 0.341, None),  # 5
    (-2.276, 0.274, (1.65, 21.5)),
    (9.791, 0.05, None),
    (-19.65, 1.075, (1.544, 55.9)),
    (-0.771, 0.161, None),
    (1.468, 0.422, (1.53, 55.8)),  # 10
    (0.579, 0.65, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.383, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.8914, 1.0644e-01, -3.2463e-02, 1.2713e-02, 2.2405e-02, -6.7421e-03, -7.6764e-03, 0.0),
    2: (-90.0, 3.6654e-01, -4.964e-01, 7.72e-01, -5.6495e-01, 1.1875e-01, -1.1341e-02, 0.0),
    4: (-90.0, -6.6463e-02, -4.4187e-02, -1.8314e+00, 3.385e+00, -6.1035e+00, 0.0, 0.0),
    5: (4.9926, -2.82e-01, 3.7181e-01, -2.365e+00, 4.84e+00, -4.6226e+00, 0.0, 0.0),
    6: (-3.6821, -6.498e-01, 1.9431e-01, 6.8529e-02, 2.3004e-01, -3.7581e-02, 0.0, 0.0),
    7: (-90.0, -3.6479e-01, 6.3285e-02, 3.3786e-01, -3.2426e-01, 9.3106e-02, 0.0, 0.0),
    8: (75.934, 9.6002e-03, -4.2921e-01, 9.2384e-01, -1.0506e+00, 7.2273e-01, -2.9664e-01, 5.5527e-02),
    9: (-2.1087, -8.2755e-02, 5.1528e-02, -3.3782e-02, 3.0382e-03, 1.7468e-02, -5.5967e-03, 0.0),
    10: (-21.881, -3.5287e-02, -4.9412e-02, 3.7224e-02, -1.233e-02, 2.3134e-03, -2.3297e-04, 9.5769e-06),
    11: (-3.6683, -8.2366e-02, 2.8479e-02, -7.49e-03, 1.235e-03, -1.2526e-04, 7.5613e-06, -2.3096e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9435985B2/embodiment-1")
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
