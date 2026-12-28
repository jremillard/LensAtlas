"""US8305697B1/embodiment-8: miniature camera lens, 5 elements, 4.18 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.18 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.55322, 0.577, (1.535, 56.3)),  # 1
    (-41.399, 0.043, None),
    (INF, 0.077, None),  # 3: stop
    (17.1822, 0.26, (1.65, 21.4)),
    (3.0421, 0.607, None),  # 5
    (-6.1324, 0.546, (1.583, 30.2)),
    (-49.7963, 0.246, None),
    (-4.0952, 0.78, (1.535, 56.3)),
    (-0.85655, 0.301, None),
    (-3.1735, 0.37, (1.535, 56.3)),  # 10
    (1.47994, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.279, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-5.68999, 1.84603e-01, -1.36607e-01, 1.09162e-01, -7.48311e-02, 1.7474e-02, -1.19975e-02),
    2: (-50.0, -2.78229e-02, 3.52353e-02, -7.98148e-02, 1.51195e-01, -2.84792e-01, 1.96957e-01),
    4: (-90.0, -3.34747e-02, 1.2499e-01, -5.37597e-02, -8.08849e-02, 1.88871e-01, -1.08148e-01),
    5: (-4.15231, 5.6184e-03, 1.47884e-01, -1.86419e-01, 3.78728e-01, -4.25975e-01, 2.39118e-01),
    6: (-50.0, -1.70141e-01, -6.24383e-02, 1.11069e-01, -8.95226e-02, 3.26423e-02, 0.0),
    7: (-38.5963, -9.98428e-02, -4.48656e-02, 6.74573e-02, -3.5341e-02, 9.52336e-03, 0.0),
    8: (6.74256, -9.30857e-02, 1.41683e-01, -1.55451e-01, 1.32393e-01, -6.5325e-02, 1.32369e-02),
    9: (-2.91071, -1.16608e-01, 1.2435e-01, -6.96495e-02, 3.04712e-02, -1.05552e-02, 1.67004e-03),
    10: (-1.16996, 1.04959e-01, -5.17874e-02, 1.00689e-02, -4.33592e-04, -8.68353e-05, 8.30635e-06),
    11: (-11.0413, -2.71076e-02, 8.67039e-03, -4.07081e-03, 8.67599e-04, -9.10008e-05, 3.95623e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8305697B1/embodiment-8")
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
