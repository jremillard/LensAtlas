"""US9753247B2/embodiment-7: miniature camera lens, 4 elements, 4.09 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.09 / 2.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.64, 0.444, (1.535, 55.7)),  # 1
    (-21.982, -0.02, None),
    (INF, 0.076, None),  # 3: stop
    (13.042, 0.78, (1.65, 21.4)),
    (2.871, 0.849, None),  # 5
    (3.635, 0.477, (1.535, 55.7)),
    (8.495, 0.361, None),
    (-46.893, 0.9, (1.535, 55.7)),
    (2.23, 0.25, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.201, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.7712, 1.3423e-01, -1.1374e-01, -6.4369e-02, -1.1032e-01, 2.384e-01, 2.3631e-01, -3.4262e-01),
    2: (-1.0, -2.4544e-01, 3.2891e-01, -2.4909e-01, 1.424e-01, 1.2284e-01, 9.7207e-02, -4.9082e-01),
    4: (-1.0, -1.7918e-01, 3.1464e-01, -5.5037e-02, 2.2967e-01, -5.05e-01, 1.5255e-01, 2.2602e-01),
    5: (1.1741, -1.3802e-02, 1.03e-01, -8.251e-02, 1.0863e-01, -3.9451e-02, 2.6958e-01, -3.3504e-01),
    6: (4.725, -6.1748e-02, -7.5192e-02, 8.5919e-02, -5.8381e-02, 0.0, 0.0, 0.0),
    7: (-3.0232, -1.0119e-01, 2.3181e-02, -3.7884e-02, 2.2245e-02, -9.8787e-03, 3.7003e-04, 0.0),
    8: (-20.0, -3.105e-01, 2.77e-01, -2.8468e-01, 1.3938e-01, -2.0445e-02, -1.7637e-03, 0.0),
    9: (-0.41408, -2.5754e-01, 1.8884e-01, -1.0357e-01, 3.007e-02, -4.2931e-03, 2.3726e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753247B2/embodiment-7")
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
