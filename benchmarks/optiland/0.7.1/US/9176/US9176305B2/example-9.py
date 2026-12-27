"""US9176305B2/example-9: camera lens, 6 elements, 5.73 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.73 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.4937, 1.75, (1.58913, 61.1)),  # 1
    (3.6799, 1.75, None),
    (5.1194, 2.5, (1.883, 40.8)),
    (-16.9897, 0.25, None),
    (INF, 0.7, None),  # 5: stop
    (-4.39, 0.8, (1.61396, 25.5)),
    (5.2986, 0.5, None),
    (40.0009, 2.95, (1.5168, 64.2)),
    (-5.1357, 0.15, None),
    (3.9859, 2.85, (1.51104, 56.8)),  # 10
    (-8.1683, 1.0, None),
    (-8.5372, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 1.1295, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 2.1977942e-02, -6.527527e-02, 8.7612198e-02, -5.9062691e-02, 2.0919606e-02, -3.0847678e-03),
    7: (-1.0, 6.6446013e-03, -1.4772937e-02, 7.7478052e-03, 2.5016146e-03, -2.3235149e-03, 4.3142087e-04),
    10: (-1.0, -8.24177e-04, -2.2395355e-04, -8.0206578e-04, 6.5319208e-04, -1.9993176e-04, 2.3038316e-05),
    11: (-1.0, 2.6899183e-03, -6.7725995e-03, 4.4443686e-03, -1.7749675e-03, 3.5968411e-04, -2.5737104e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9176305B2/example-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
