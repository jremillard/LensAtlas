"""US10295789B2/embodiment-3: miniature camera lens, 4 elements, 5.39 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 5.39 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.419, None),  # 1
    (INF, -0.419, None),  # 2: stop
    (1.568, 1.063, (1.535, 55.6)),
    (-68.557, 0.111, None),
    (86.844, 0.356, (1.65, 21.4)),  # 5
    (2.741, 1.39, None),
    (-14.829, 0.631, (1.65, 21.4)),
    (-3.676, 0.322, None),
    (-2.282, 0.301, (1.535, 55.6)),
    (-43.042, 0.463, None),  # 10
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-1.3224, 4.0791e-02, 5.3619e-03, 4.4121e-04, 1.6593e-03, -1.197e-04, -8.184e-05),
    4: (-500.0, 5.8211e-03, 3.5265e-03, -1.0191e-02, 9.5285e-03, -1.9003e-03, -3.3649e-03),
    5: (-497.55, 2.6106e-03, 1.3653e-02, -2.2613e-02, 6.2832e-03, 1.4214e-02, -1.3476e-02),
    6: (1.836, 3.6775e-02, 1.3407e-02, 3.5198e-02, -3.0582e-02, 2.4346e-02, 1.101e-02),
    7: (90.345, -5.6224e-02, 2.9983e-02, -9.3283e-02, 6.0398e-02, -2.4896e-02, 2.3473e-03),
    8: (4.16, -1.254e-02, 4.3167e-02, -8.522e-02, 5.2475e-02, -1.5864e-02, 2.0125e-03),
    9: (0.46533, -1.7686e-02, 4.8501e-02, -5.8019e-02, 3.8589e-02, -1.1114e-02, 1.1872e-03),
    10: (-500.0, -5.2063e-02, 4.5208e-04, 7.4355e-03, -2.5765e-03, 2.7716e-04, -5.0949e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10295789B2/embodiment-3")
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
