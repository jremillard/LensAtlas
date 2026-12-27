"""US9557532B2/embodiment-7: miniature camera lens, 6 elements, 4.79 mm, f/2.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.79 / 2.15

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.25, None),  # 1: stop
    (2.208, 0.468, (1.535, 56.3)),
    (7.625, 0.069, None),
    (2.56, 0.26, (1.64, 23.3)),
    (1.736, 0.273, None),  # 5
    (4.643, 0.57, (1.544, 55.9)),
    (7.32, 0.248, None),
    (3.85, 0.368, (1.544, 55.9)),
    (31.07, 0.673, None),
    (-1.166, 0.367, (1.614, 25.6)),  # 10
    (-1.423, 0.03, None),
    (2.549, 1.202, (1.535, 56.3)),
    (1.98, 0.8, None),
    (INF, 0.28, (1.517, 64.2)),
    (INF, 0.486, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1535, 1.5803e-03, -6.7466e-03, -2.2964e-03, -3.9256e-03, 5.5522e-03, -2.1967e-03, 0.0),
    3: (-90.0, -4.186e-02, 3.3679e-02, -1.6783e-02, 1.0731e-03, 2.8359e-03, -7.3836e-04, 0.0),
    4: (-16.047, -4.062e-02, 1.8878e-02, 8.3696e-03, -6.2242e-03, 1.6201e-03, 8.5628e-05, 0.0),
    5: (-4.899, 3.2028e-03, 8.7378e-03, 1.5782e-02, -1.6039e-02, 5.0304e-03, -3.4298e-04, 0.0),
    6: (-22.49, 1.4096e-02, 9.9094e-04, 1.036e-03, -4.2467e-04, -1.4073e-04, 0.0, 0.0),
    7: (-55.895, -4.3951e-02, 3.801e-03, 1.781e-03, -5.0986e-03, 8.9205e-04, 0.0, 0.0),
    8: (-3.9384, -5.2839e-02, -3.3287e-03, -8.6064e-04, -5.8865e-03, 8.3359e-04, 1.3074e-03, -7.4555e-04),
    9: (20.0, -1.395e-02, -1.1583e-02, -4.5097e-04, 8.3765e-04, -2.6e-04, 1.0683e-04, 0.0),
    10: (-3.7644, -1.7834e-02, -9.8058e-03, 1.1222e-02, -2.8526e-03, 2.114e-04, 8.172e-05, -5.5907e-05),
    11: (-0.80324, 5.1101e-02, -6.8961e-03, 3.5678e-03, 5.7303e-04, -1.9845e-04, -8.156e-05, 1.6416e-05),
    12: (-16.625, -6.9539e-02, 2.097e-02, -8.0047e-03, 2.5886e-03, -4.513e-04, 3.8468e-05, -1.2843e-06),
    13: (-5.624, -3.2627e-02, 7.3856e-03, -1.7413e-03, 2.9843e-04, -3.3194e-05, 2.0762e-06, -5.4614e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9557532B2/embodiment-7")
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
