"""US12730281B2/embodiment-6: camera lens, 4 elements, 14.77 mm, f/2.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 14.77 / 2.73

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.597, None),  # 1: stop
    (5.6772, 1.327, (1.562, 44.6)),
    (-4.2998, 0.112, None),
    (-9.8, 0.35, (1.614, 25.6)),
    (-12.0, 0.2, None),  # 5
    (3.9964, 0.3, (1.587, 28.3)),
    (1.6173, 0.745, None),
    (-5.223, 0.466, (1.534, 56)),
    (-4.3778, 0.034, None),
    (INF, 0.3, None),  # 10
    (INF, 14.3, (1.545, 56.1)),
    (INF, 0.1, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.814, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    2: (-2.3827, 2.0082119e-03, -1.946075e-03, 1.434024e-03, -7.6288589e-04, 2.5215178e-04, -5.0411575e-05, 5.9898681e-06, -3.912347e-07, 1.0882761e-08, 0.0, 0.0),
    3: (-4.36059, 6.0471695e-03, 2.2312871e-02, -1.8509935e-02, 7.4521011e-03, -1.8078057e-03, 2.7582579e-04, -2.5901724e-05, 1.3663343e-06, -3.085843e-08, 0.0, 0.0),
    4: (-37.0318, -2.459027e-02, 8.156909e-02, -6.8874252e-02, 4.3306213e-02, -2.1048315e-02, 7.5220799e-03, -1.8992196e-03, 3.2592822e-04, -3.5990938e-05, 2.3027001e-06, -6.4862202e-08),
    5: (0.0, 3.2112217e-02, -1.1089874e-02, 1.8740521e-02, -6.8995953e-03, -2.7821245e-04, 5.4387791e-04, 1.5619776e-05, -6.7796882e-05, 1.789145e-05, -1.9368124e-06, 7.8028672e-08),
    6: (0.0, 5.5837291e-02, -1.8522208e-01, 2.0880377e-01, -1.3475995e-01, 5.5604679e-02, -1.5812815e-02, 3.2992365e-03, -5.2250637e-04, 6.0405581e-05, -4.4159463e-06, 1.4742256e-07),
    7: (-3.77463, 9.0660318e-02, -1.9842279e-01, 2.2226993e-01, -1.4799668e-01, 6.1060733e-02, -1.5913658e-02, 2.563324e-03, -2.3293701e-04, 9.1005829e-06, 0.0, 0.0),
    8: (0.0, 3.3195545e-02, -1.014756e-02, -2.0890235e-03, 1.2719413e-02, -1.046148e-02, 4.1210891e-03, -8.7922033e-04, 9.853597e-05, -4.5984488e-06, 0.0, 0.0),
    9: (-17.7127, -9.5244035e-03, 7.8661246e-03, -7.0598788e-03, 8.5281534e-03, -5.8575218e-03, 2.3238229e-03, -5.2444147e-04, 6.2594603e-05, -3.0855279e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12730281B2/embodiment-6")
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
