"""US9706093B2/embodiment-5: miniature camera lens, 7 elements, 4.93 mm, f/2.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.93 / 2.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.298, None),  # 1: stop
    (1.768, 0.659, (1.535, 55.7)),
    (56.102, 0.05, None),
    (-41.07, 0.28, (1.639, 23.5)),
    (4.27, 0.214, None),  # 5
    (4.288, 0.312, (1.544, 55.9)),
    (5.004, 0.242, None),
    (7.87, 0.284, (1.639, 23.5)),
    (6.446, 0.299, None),
    (-11.573, 0.408, (1.544, 55.9)),  # 10
    (-3.928, 0.403, None),
    (5.596, 0.315, (1.583, 30.2)),
    (10.962, 0.687, None),
    (-46.92, 0.398, (1.544, 55.9)),
    (2.304, 0.4, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.249, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.039271, -1.5959e-03, -3.3386e-03, -1.0893e-03, -5.7545e-03, 6.4057e-03, -6.5069e-03, 0.0),
    3: (40.0, -5.3428e-02, 6.9472e-02, -5.9709e-02, 1.8689e-02, 6.4985e-04, -6.7694e-03, 0.0),
    4: (90.0, -2.9594e-02, 7.1244e-02, -1.6422e-02, -2.2525e-02, 2.1912e-02, -7.4544e-03, 0.0),
    5: (-0.61044, 1.3068e-02, 2.2157e-02, 1.1943e-02, -1.5604e-03, 1.2121e-02, -5.0219e-03, 0.0),
    6: (-9.4495, -1.3379e-02, -2.5819e-02, -2.6454e-02, 3.8215e-02, -8.1341e-03, 2.6884e-03, 0.0),
    7: (-18.781, -6.3922e-03, -1.6463e-02, -1.436e-02, 1.4517e-03, 2.7419e-03, 0.0, 0.0),
    8: (-90.0, -1.0736e-01, 2.8007e-02, -1.8599e-03, -6.7075e-03, -4.3673e-04, 0.0, 0.0),
    9: (-29.945, -1.1365e-01, 1.5821e-02, -2.0513e-03, -8.9044e-03, 1.1063e-02, -4.0069e-03, 5.7516e-04),
    10: (69.745, 5.5378e-03, -6.5774e-02, 4.8435e-02, -5.2428e-02, 2.3869e-02, -2.9644e-03, 0.0),
    11: (2.54, 6.9241e-03, -4.5722e-02, 4.181e-02, -2.916e-02, 9.1662e-03, -8.0345e-04, 0.0),
    12: (-10.252, -8.3358e-03, -7.6866e-02, 1.617e-02, 8.0143e-03, -4.7939e-03, 6.6313e-04, 0.0),
    13: (11.42, 3.0217e-02, -1.021e-01, 4.7675e-02, -1.0924e-02, 1.3539e-03, -7.3421e-05, 0.0),
    14: (-1.0, -1.4433e-01, 4.314e-02, -3.9431e-03, -5.0414e-04, 1.5731e-04, -1.4437e-05, 4.7441e-07),
    15: (-11.263, -7.8855e-02, 2.0785e-02, -2.0176e-03, -3.1466e-04, 9.8165e-05, -9.3356e-06, 3.185e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9706093B2/embodiment-5")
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
