"""US10228545B2/embodiment-4: camera lens, 6 elements, 13.472 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 13.472 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -2.045, None),  # 1: stop
    (4.177832246, 3.342, (1.565, 58)),
    (-9.61787951, 0.053, None),
    (71.36247508, 0.343, (1.661, 20.4)),
    (5.941590375, 0.95, None),  # 5
    (19.73575335, 0.502, (1.514, 56.8)),
    (3.972612214, 0.321, None),
    (6.049632416, 0.3, (1.607, 26.6)),
    (12.26616556, 2.967, None),
    (-13.05009885, 1.342, (1.661, 20.4)),  # 10
    (-4.72566111, 0.096, None),
    (-3.208623598, 0.484, (1.565, 54.5)),
    (-11.67056964, 0.1, None),
    (INF, 0.2, (1.517, 64.13)),
    (INF, 1.703, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3213169, 2.749899e-04, 4.528526e-06, 1.448662e-06, -1.455003e-07),
    3: (-50.0, 1.462353e-03, -2.967185e-05, -5.000845e-07, 1.76469e-08),
    4: (50.0, -3.003593e-04, 4.62024e-04, 5.854529e-06, -1.266494e-06),
    5: (-4.844017, -7.920611e-04, 1.283972e-03, -9.063315e-05, 1.785282e-05),
    6: (47.14284, -9.73839e-04, -1.071698e-04, 1.290443e-04, -7.960472e-06),
    7: (0.814257, -1.709341e-02, 5.554932e-04, -1.168552e-04, -4.764917e-06),
    8: (-6.729221, -3.972226e-03, -3.120887e-04, 8.35089e-05, -2.596437e-05),
    9: (-49.54068, 6.179134e-03, -2.656622e-04, 2.207535e-04, -2.276446e-05),
    10: (13.42117, -4.829538e-03, -7.756697e-04, 6.064779e-05, -7.439329e-06),
    11: (-17.50805, -6.270057e-03, -6.0542e-04, 6.109993e-05, -3.430805e-06),
    12: (-9.133431, -1.25057e-03, -2.96885e-05, 7.20022e-06, -1.45297e-07),
    13: (-38.73936, -5.270301e-04, 1.272202e-05, -1.013914e-05, 2.966795e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10228545B2/embodiment-4")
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
