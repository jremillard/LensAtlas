"""US9880373B2/embodiment-6: miniature camera lens, 5 elements, 6.01 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.01 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.436, None),  # 1: stop
    (1.531, 1.068, (1.53, 55.8)),
    (54.067, 0.221, None),
    (-3.887, 0.3, (1.65, 21.5)),
    (-39.267, 0.148, None),  # 5
    (-4.233, 0.32, (1.65, 21.5)),
    (-4.861, 0.769, None),
    (-18.62, 0.823, (1.544, 56)),
    (4.009, 0.323, None),
    (-100.0, 1.198, (1.639, 23.5)),  # 10
    (-52.301, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.319, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4285, 5.0162e-02, 8.5032e-03, -4.6244e-04, 3.8855e-03, -1.355e-03, 0.0, 0.0),
    3: (-9.4628, 3.7702e-02, -2.8467e-02, -2.6098e-02, 1.1042e-02, 4.5001e-03, 0.0, 0.0),
    4: (-23.684, 5.7703e-02, -2.8271e-01, 4.5691e-01, -6.9522e-01, 6.7615e-01, -2.6225e-01, 0.0),
    5: (-90.0, 4.5484e-02, -4.3623e-01, 2.0866e-01, 3.8424e-01, -5.2115e-01, 1.8081e-01, 0.0),
    6: (-0.000000000000000032549, -5.077e-02, 7.3058e-02, -1.2662e+00, 3.4427e+00, -3.7655e+00, 1.4062e+00, 3.6434e-02),
    7: (-2.295, 4.7219e-02, 1.2163e-01, -3.7933e-01, 1.1938e+00, -1.4998e+00, 7.5271e-01, -1.0623e-01),
    8: (-2.5657, -3.9372e-02, -3.8446e-02, 6.1743e-02, -3.1998e-02, 6.3736e-03, 6.6901e-05, -1.1614e-04),
    9: (-25.399, 1.392e-02, -4.5974e-02, 2.8379e-02, -9.5644e-03, 1.8122e-03, -1.8641e-04, 8.0409e-06),
    10: (-1.3963, -8.3179e-03, -4.674e-03, -1.6234e-03, 2.2962e-03, -8.1429e-04, 1.3018e-04, -7.9548e-06),
    11: (0.000000022647, -1.7977e-02, -6.0815e-03, 3.8442e-03, -9.6053e-04, 1.1465e-04, -5.3314e-06, 3.0672e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9880373B2/embodiment-6")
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
