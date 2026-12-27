"""US8451545B2/embodiment-6: miniature camera lens, 5 elements, 4.44 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.44 / 3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.804009, 0.524, (1.544, 55.9)),  # 1
    (113.600087, 0.05, None),
    (INF, 0.05, None),  # 3: stop
    (6.346443, 0.25, (1.634, 23.8)),
    (2.569306, 0.56, None),  # 5
    (10.272469, 0.49, (1.634, 23.8)),
    (7.118337, 0.47, None),
    (-19.029392, 0.916, (1.544, 55.9)),
    (-0.792057, 0.196, None),
    (-1.484695, 0.28, (1.544, 55.9)),  # 10
    (1.497125, 0.5, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.694, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.860551, -1.60172e-02, 4.32136e-03, 3.77047e-02, -8.23865e-02, 5.15429e-02, 8.10507e-04),
    2: (50.0, -5.36724e-02, 1.04231e-01, 1.51298e-01, -3.2986e-01, -4.43656e-01, 8.52567e-01),
    4: (1.18679, -2.0555e-01, 3.31699e-01, -1.76025e-01, -3.9897e-01, 4.29156e-01, -1.13058e-02),
    5: (2.85522, -1.97878e-01, 2.28309e-01, -2.4503e-01, 8.37582e-02, -2.15686e-02, 2.9964e-02),
    6: (-20.0, -8.89323e-02, 7.01936e-04, 4.74684e-02, -4.1877e-02, 1.19403e-02, -4.6046e-03),
    7: (16.2696, -8.1513e-02, 2.122e-02, -5.02386e-03, 1.12441e-02, -2.94916e-03, 5.57775e-05),
    8: (-48.6804, -7.19781e-02, 2.8705e-02, -1.82441e-02, 9.83787e-04, 1.26479e-03, 2.08258e-04),
    9: (-3.91946, -7.15261e-02, 3.81708e-02, -1.1265e-02, 8.51052e-04, 4.21388e-04, -6.47436e-05),
    10: (-14.011, -3.56895e-02, 3.40509e-03, 1.76919e-03, -2.07794e-04, 8.97288e-06, -2.16751e-06),
    11: (-15.6266, -4.00646e-02, 5.48056e-03, -8.33428e-04, 2.44574e-05, 6.16287e-06, 2.93007e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8451545B2/embodiment-6")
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
