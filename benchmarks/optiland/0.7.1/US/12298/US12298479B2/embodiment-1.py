"""US12298479B2/embodiment-1: wide-angle lens, 6 elements, 1.08 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.08 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.468, 0.26, (1.545, 55.912)),  # 1
    (6.464, 0.08, None),
    (1.316, 0.34, (1.636, 23.785)),
    (1.16, 0.342, None),
    (INF, 0.036, None),  # 5: stop
    (5.12, 0.447, (1.545, 55.912)),
    (-0.874, 0.246, None),
    (-4.096, 0.413, (1.545, 55.912)),
    (-7.323, 0.1, None),
    (118.0, 0.2, (1.661, 20.412)),  # 10
    (8.41, 0.15, None),
    (0.631, 0.46, (1.535, 55.796)),
    (1.26, 0.333, None),
    (INF, 0.21, (1.517, 64.167)),
    (INF, 0.286, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-38.029, 1.0549e+00, -2.9249e+00, 5.3161e+00, -6.6854e+00, 5.9172e+00, -3.6035e+00, 1.4308e+00, -3.3203e-01, 3.4078e-02),
    2: (57.213, 3.4611e+00, -1.0966e+01, 1.4692e+01, -1.2659e-01, -1.7355e+01, 1.3285e+01, -3.339e+00, 0.0, 0.0),
    3: (0.81331, 1.0789e+00, -2.288e+00, -6.885e+00, 7.8174e+01, -2.5516e+02, 2.5014e+02, 7.1159e+02, -2.162e+03, 1.6135e+03),
    4: (3.9253, -3.7137e-02, 1.2798e+01, -1.6364e+02, 1.5315e+03, -8.6391e+03, 2.6963e+04, -3.63e+04, 0.0, 0.0),
    6: (63.895, -1.7939e-01, -4.3684e-01, 1.4994e+01, -3.4239e+02, 2.9964e+03, -1.255e+04, 2.0571e+04, 0.0, 0.0),
    7: (0.72372, 1.3401e-01, 2.2092e+00, -2.6966e+01, 1.4682e+02, -4.2029e+02, 5.4529e+02, -2.054e+02, 0.0, 0.0),
    8: (18.897, -2.9437e-01, 8.5436e+00, -8.1864e+01, 4.7847e+02, -1.8459e+03, 4.6604e+03, -7.3843e+03, 6.6214e+03, -2.5413e+03),
    9: (71.055, -4.7535e+00, 3.28e+01, -1.576e+02, 5.4509e+02, -1.3734e+03, 2.4455e+03, -2.8688e+03, 1.9486e+03, -5.6747e+02),
    10: (-99.0, -6.0778e+00, 3.5259e+01, -1.0555e+02, 1.5744e+02, -1.816e+01, -3.5487e+02, 6.1554e+02, -4.5292e+02, 1.2936e+02),
    11: (53.072, -3.4965e+00, 1.6124e+01, -3.8016e+01, 5.5752e+01, -5.3988e+01, 3.5056e+01, -1.4983e+01, 3.8981e+00, -4.7948e-01),
    12: (-3.5078, -3.9786e-01, 1.0455e+00, -3.1085e+00, 5.8033e+00, -6.5492e+00, 4.4504e+00, -1.7766e+00, 3.8386e-01, -3.4663e-02),
    13: (-2.4153, 4.0388e-01, -2.036e+00, 3.9825e+00, -4.6379e+00, 3.4335e+00, -1.6266e+00, 4.7563e-01, -7.7911e-02, 5.4557e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12298479B2/embodiment-1")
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
