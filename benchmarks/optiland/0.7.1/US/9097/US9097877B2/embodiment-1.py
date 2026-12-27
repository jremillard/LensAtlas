"""US9097877B2/embodiment-1: miniature camera lens, 5 elements, 2.73 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.73 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.568, 0.298, (1.572, 55)),  # 1
    (9.076, -0.021, None),
    (INF, 0.184, None),  # 3: stop
    (2.56, 0.611, (1.544, 55.9)),
    (-10.0, 0.323, None),  # 5
    (-1.273, 0.55, (1.544, 55.9)),
    (-0.998, 0.035, None),
    (27.947, 0.3, (1.65, 21.4)),
    (2.962, 0.05, None),
    (1.256, 0.667, (1.535, 55.7)),  # 10
    (1.167, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-38.307, -8.1595e-02, -1.0128e-01, 2.2728e-01, -1.1272e+00, 5.1239e-01, 2.2729e+00, -3.2354e+00),
    2: (1.0, -3.3171e-01, 1.1147e-03, -5.3702e-01, 1.8155e+00, -3.9189e+00, 2.6728e+00, 1.1871e+00),
    4: (-3.3573, -2.4973e-01, -2.5265e-01, 3.6524e-02, -8.9325e-01, 1.0872e+00, -2.5272e+00, 1.963e+00),
    5: (-30.0, -1.9603e-02, -2.909e-01, -6.1478e-02, 4.7196e-02, 1.0681e-01, -1.0253e-01, -1.3549e-02),
    6: (-6.3873, 1.9484e-02, -8.3843e-02, -1.717e-01, 1.4355e-01, 9.6947e-02, 5.0394e-02, -7.8123e-02),
    7: (-0.63562, -1.2448e-01, 1.1929e-01, -1.2193e-02, -8.7244e-03, -7.508e-03, -3.9236e-03, 4.1302e-02),
    8: (-1.0, -4.9237e-01, -6.5247e-02, 1.5343e-01, 7.4669e-02, -5.15e-03, -2.2189e-02, 5.481e-04),
    9: (-10.0, -4.0693e-01, 1.4512e-01, -2.7487e-03, 1.9818e-02, 3.9251e-03, -5.9128e-03, 3.3487e-04),
    10: (-8.981, -3.883e-02, -1.0491e-01, 9.6144e-02, -3.5469e-02, 4.8401e-03, 0.0, 0.0),
    11: (-4.806, -4.3764e-02, -2.5254e-03, 3.272e-03, -8.6888e-04, 5.4158e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9097877B2/embodiment-1")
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
