"""US10816757B2/embodiment-5: camera lens, 5 elements, 5.61 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.61 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.335776598, 0.6, (1.76181, 26.5988)),  # 1
    (2.617784073, 1.549, None),
    (14.61886373, 3.294, (1.788, 47.4726)),
    (-4.223985534, 0.2, None),
    (INF, 2.178, None),  # 5: stop
    (-2.110777373, 1.755, (1.5112, 56.8)),
    (-2.407652844, 0.2, None),
    (9.176181541, 2.659, (1.66672, 48.4005)),
    (-14.14978658, 0.001, None),
    (-14.14978658, 0.6, (1.92285, 18.8915)),  # 10
    (12.52591863, 0.472, None),
    (INF, 0.61, (1.517, 64.13)),
    (INF, 0.89, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.871778e-04, -9.709369e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 4.097656e-03, -1.744393e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.09379, 1.895111e-02, -5.777729e-02, 6.927662e-02, -4.271809e-02, 1.414412e-02, -2.376358e-03, 1.587262e-04),
    7: (-0.2098885, 1.083314e-02, -3.03082e-03, 2.536185e-03, -9.221773e-04, 1.88715e-04, -1.935029e-05, 8.082645e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10816757B2/embodiment-5")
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
