"""US12271053B2/embodiment-8: wide-angle lens, 4 elements, 2.2 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 2.2 / 2

ROWS = [  # radius, thickness, (index, Abbe number)
    (17.5954, 0.58, (1.787, 46.6)),  # 1
    (2.0216, 2.728, None),
    (2.9007, 1.401, (1.787, 46.6)),
    (-7.9635, -0.025, None),
    (INF, 0.95, None),  # 5: stop
    (-1.7552, 0.665, (1.656, 18.4)),
    (-1.8451, 0.05, None),
    (26.9078, 0.84, (1.535, 56)),
    (-9.7549, 1.6, None),
    (INF, 0.7, (1.508, 64.2)),  # 10
    (INF, 0.761, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (-2.59856, -7.63731212e-02, 6.09989301e-02, -4.54557226e-02, 3.90851343e-02, -1.98134777e-02, 3.7810017e-03),
    7: (-6.6399, -8.51766656e-02, 8.71194723e-02, -5.19451163e-02, 2.33042651e-02, -5.16090193e-03, 3.70382691e-04),
    8: (71.6119, 2.58540331e-02, -1.04011207e-02, 1.15327143e-03, 5.62397456e-04, -1.23625709e-04, 6.00818009e-06),
    9: (19.9643, -7.91180393e-03, 2.32183972e-03, 1.35155186e-03, -9.73310465e-04, 2.61052461e-04, -1.84744197e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12271053B2/embodiment-8")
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
