"""US10690883B2/embodiment-1: miniature camera lens, 5 elements, 3.04 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.04 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.01438621, 0.75, (1.514, 56.8)),  # 1
    (2.040696375, 3.602, None),
    (INF, -0.412, None),  # 3: stop
    (2.45222384, 0.895, (1.565, 58)),
    (6.705898264, 0.561, None),  # 5
    (16.39663088, 0.932, (1.565, 58)),
    (-6.073735083, 0.656, None),
    (4.421363446, 1.816, (1.565, 58)),
    (-2.387933519, 0.405, None),
    (-1.646639396, 0.645, (1.65, 21.4)),  # 10
    (23.53222697, 0.1, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.412, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.1882119, 7.686381e-04, 4.630306e-04, 3.178966e-05, -1.773597e-05, 1.620619e-06, -4.916041e-08),
    2: (-1.927558, 3.070422e-02, -3.565153e-03, 2.062259e-03, -1.571117e-04, -4.694004e-05, 7.39998e-06),
    4: (-6.483417, 5.439775e-02, -7.980567e-03, -3.537039e-04, 2.844845e-03, -1.025049e-03, 1.913679e-04),
    5: (17.66123, 7.241691e-03, -8.359563e-03, 1.30343e-02, -6.95535e-03, 1.366262e-03, 3.588298e-04),
    6: (-50.0, -2.985209e-02, -7.175713e-03, 4.284107e-03, -5.492349e-03, 1.232072e-03, -4.107269e-04),
    7: (-35.44648, -6.315366e-02, 6.03804e-03, 4.674156e-03, -8.031117e-03, 3.319791e-03, -5.356799e-04),
    8: (-31.67522, -1.903506e-03, -1.806837e-03, -1.670355e-03, 4.791024e-04, -5.594125e-05, 3.704401e-07),
    9: (-2.470764, -2.346908e-04, 2.481207e-03, -5.862277e-04, -1.955029e-04, 1.880941e-05, 1.132586e-06),
    10: (-1.570351, -4.250059e-04, -1.591781e-04, -3.752177e-05, -9.210114e-05, -1.101797e-05, 3.53632e-06),
    11: (49.28899, -4.625703e-03, -7.108872e-04, 3.429244e-05, 2.887298e-06, 3.684628e-07, -4.741322e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10690883B2/embodiment-1")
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
