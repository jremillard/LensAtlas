"""US12436366B2/embodiment-8: camera lens, 5 elements, 14.52 mm, f/3.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.52 / 3.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.71, None),  # 1: stop
    (3.589, 1.265, (1.545, 56.1)),
    (-10.4405, 0.337, None),
    (-2.6107, 0.632, (1.637, 22.8)),
    (-59.0287, 0.519, None),  # 5
    (2.6725, 0.61, (1.686, 18.4)),
    (3.9401, 0.63, None),
    (INF, 0.169, None),
    (16.1998, 0.2, (1.587, 28.3)),
    (14.9242, 1.24, None),  # 10
    (-22.2977, 0.287, (1.54, 50.8)),
    (48.9343, -0.31, None),
    (INF, 1.81, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 5.899, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.15347, -1.7526911e-03, 6.5721197e-04, -2.5764545e-04, -5.6771811e-05, 3.8744711e-05, -6.8176899e-06, 3.6457157e-07, 0.0),
    3: (-10.6277, 1.6089106e-02, 1.2620124e-03, -6.4127825e-03, 3.3658062e-03, -8.1760558e-04, 9.4978898e-05, -4.2423463e-06, 0.0),
    4: (-2.55169, 8.0848734e-02, -4.9832036e-02, 2.02891e-02, -5.4328365e-03, 9.6908407e-04, -1.1964012e-04, 9.644157e-06, -3.6685797e-07),
    5: (0.0, 5.0677695e-02, -4.1616335e-02, 2.1962404e-02, -7.2966694e-03, 1.4542911e-03, -1.6031738e-04, 7.5378587e-06, 0.0),
    6: (-0.442167, -1.7207938e-02, -3.437703e-03, 7.4813501e-03, -4.6782749e-03, 1.5482496e-03, -2.4238867e-04, 1.4143139e-05, 0.0),
    7: (2.66976, -2.4473016e-02, 7.7254538e-03, -2.1741697e-03, -8.9110841e-04, 6.7395134e-04, -6.7932914e-05, -8.0526828e-06, 0.0),
    9: (64.3977, -4.0768083e-02, 3.7036162e-02, -6.0313717e-04, -2.467641e-02, 2.144179e-02, -8.2570412e-03, 1.5340351e-03, -1.1340899e-04),
    10: (55.528, -2.62327e-02, 2.749961e-02, 1.7130749e-02, -4.2287277e-02, 3.2309589e-02, -1.2053153e-02, 2.2027186e-03, -1.5836517e-04),
    11: (0.0, -5.3107346e-02, 2.3460908e-02, -1.4350156e-02, 6.4045035e-03, -1.3261156e-03, -9.1330729e-06, 4.3187049e-05, -4.2190842e-06),
    12: (0.0, -5.1597113e-02, 2.7027375e-02, -2.1913033e-02, 1.3387863e-02, -5.1920498e-03, 1.2075635e-03, -1.5599062e-04, 8.7044e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12436366B2/embodiment-8")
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
