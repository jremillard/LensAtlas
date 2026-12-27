"""US11841550B2/embodiment-6: miniature camera lens, 6 elements, 4.06 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.06 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.165, None),  # 1: stop
    (-2.024, 0.357, (1.7, 17.5)),
    (-2.152, 0.051, None),
    (-7.852, 0.721, (1.544, 56)),
    (-2.142, 0.08, None),  # 5
    (INF, 3.0, (1.534, 55.9)),
    (INF, 0.05, None),
    (-19.859, 0.2, (1.679, 18.4)),
    (4.5, 0.277, None),
    (104.209, 0.986, (1.544, 56)),  # 10
    (-2.14, 0.1, None),
    (INF, 0.0, None),
    (10.718, 0.579, (1.529, 45.4)),
    (16.986, 0.135, None),
    (1.371, 0.46, (1.544, 56)),  # 15
    (0.948, 0.68, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.8307, 4.4755e-02, -2.4693e-01, 7.3128e-01, -1.1551e+00, 9.6924e-01, -3.2587e-01, 0.0),
    3: (-3.3359, 1.336e-01, -5.7725e-01, 1.3293e+00, -1.5896e+00, 9.7947e-01, -2.2762e-01, 0.0),
    4: (-15.226, 8.4074e-02, -5.9118e-01, 1.3047e+00, -1.6177e+00, 1.0871e+00, -3.4544e-01, 3.7669e-02),
    5: (1.476, -3.4266e-03, -1.8199e-02, 3.6072e-02, -3.9157e-02, 2.1783e-02, -4.828e-03, 0.0),
    8: (-15.471, 1.2952e-02, 2.9056e-03, -5.4367e-05, -1.258e-04, -1.5262e-05, 5.2688e-06, 0.0),
    9: (0.43683, 3.1549e-03, 1.8713e-03, 3.08e-04, -6.5478e-06, -2.2422e-05, -6.2325e-06, 0.0),
    10: (-1.0, 1.4065e-02, -8.6089e-03, 1.3304e-02, -6.6997e-03, 1.6359e-03, -1.5989e-04, 0.0),
    11: (-2.2739, 1.3511e-02, -2.6163e-02, 3.4392e-02, -1.8534e-02, 4.9971e-03, -6.3376e-04, 2.9025e-05),
    13: (5.6664, 3.4747e-02, -2.5041e-02, 3.2311e-02, -2.0026e-02, 6.0394e-03, -8.8281e-04, 4.9545e-05),
    14: (34.943, -8.6796e-03, 1.5329e-02, 9.3891e-04, -7.0454e-03, 3.1692e-03, -5.6188e-04, 3.5917e-05),
    15: (-4.4462, 5.506e-03, -7.9252e-02, 3.8754e-02, -7.4597e-03, 1.8086e-04, 1.2307e-04, -1.1325e-05),
    16: (-2.7333, 5.4802e-02, -1.4182e-01, 9.0088e-02, -2.9456e-02, 5.4225e-03, -5.456e-04, 2.3736e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 8, 4: 10, 5: 13, 6: 15}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US11841550B2/embodiment-6")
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
