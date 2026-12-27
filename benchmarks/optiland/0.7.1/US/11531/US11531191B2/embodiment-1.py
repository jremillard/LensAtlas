"""US11531191B2/embodiment-1: wide-angle lens, 8 elements, 7.03 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 2000.0
STOP = 1
EPD = 7.03 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.532, None),  # 1: stop
    (3.006, 0.648, (1.545, 56.1)),
    (5.489, 0.315, None),
    (7.11, 0.335, (1.66, 20.4)),
    (4.704, 0.384, None),  # 5
    (INF, -0.319, None),
    (6.425, 0.676, (1.522, 62.2)),
    (-56.797, 0.564, None),
    (130.894, 0.411, (1.679, 18.4)),
    (84.688, 0.491, None),  # 10
    (-4.111, 0.494, (1.614, 26)),
    (-6.741, 0.114, None),
    (3.04, 0.559, (1.544, 56)),
    (3.876, 0.798, None),
    (4.294, 0.674, (1.544, 56)),  # 15
    (24.175, 0.711, None),
    (-250.0, 0.718, (1.534, 55.9)),
    (3.078, 0.8, None),
    (INF, 0.11, (1.517, 64.2)),
    (INF, 0.331, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.51753, -1.9587e-03, -7.993e-04, -5.7057e-05, 1.7597e-05, -3.7719e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-3.4822, 9.8797e-04, -1.5801e-03, 8.5649e-04, -4.7925e-04, 1.8335e-05, 1.064e-05, 0.0, 0.0, 0.0),
    4: (-0.088242, -1.7042e-02, -2.842e-03, 4.4915e-03, -1.839e-03, 2.2991e-04, 5.5603e-05, -1.1385e-05, 0.0, 0.0),
    5: (-10.643, -1.0811e-03, -6.4652e-03, -5.7158e-04, 3.8768e-03, -2.3561e-03, 6.387e-04, -6.4619e-05, 0.0, 0.0),
    7: (0.15913, 6.2476e-03, -1.699e-03, -6.6797e-03, 6.9373e-03, -3.0878e-03, 6.769e-04, -5.7471e-05, 0.0, 0.0),
    8: (43.048, 1.2973e-03, -2.7486e-03, 3.8992e-03, -2.8076e-03, 1.193e-03, -2.8092e-04, 2.7998e-05, 0.0, 0.0),
    9: (-99.0, -1.5364e-02, -3.9914e-03, -2.0733e-04, -1.7291e-04, 2.5362e-04, -8.7525e-05, 9.7613e-06, 0.0, 0.0),
    10: (-99.0, 9.3674e-04, -1.4168e-02, 1.0175e-02, -5.7557e-03, 2.0269e-03, -4.1845e-04, 4.6394e-05, -2.0806e-06, 0.0),
    11: (0.1551, 5.069e-02, -4.0851e-02, 2.4104e-02, -9.3661e-03, 2.3032e-03, -3.441e-04, 2.8656e-05, -1.0293e-06, 0.0),
    12: (-0.81276, 1.4244e-02, -1.8841e-02, 8.5664e-03, -2.3905e-03, 4.3275e-04, -4.67e-05, 2.6629e-06, -6.118e-08, 0.0),
    13: (-12.377, 9.4115e-03, -2.1847e-03, 2.7347e-04, -1.3536e-04, 3.3191e-05, -4.1003e-06, 2.7285e-07, -9.2741e-09, 1.2576e-10),
    14: (-4.6728, -2.3377e-02, 1.3568e-02, -4.2054e-03, 7.2938e-04, -7.8688e-05, 5.3471e-06, -2.2043e-07, 5.0002e-09, -4.7646e-11),
    15: (-1.0088, 2.8495e-03, -5.2422e-03, 9.5495e-04, -1.6187e-04, 1.9364e-05, -1.3427e-06, 5.2037e-08, -1.0533e-09, 8.6926e-12),
    16: (9.5988, 2.6648e-02, -7.8713e-03, 8.5806e-04, -4.6016e-05, 9.6154e-07, 2.0654e-08, -1.6262e-09, 3.3835e-11, -2.4029e-13),
    17: (-99.0, -3.2521e-02, 5.9251e-03, -5.0453e-04, 2.0536e-05, -1.533e-07, -2.0859e-08, 8.9381e-10, -1.5168e-11, 9.7717e-14),
    18: (-6.6218, -2.1202e-02, 3.4197e-03, -3.3913e-04, 2.1384e-05, -8.8415e-07, 2.3723e-08, -3.9505e-10, 3.6991e-12, -1.4898e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11531191B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
