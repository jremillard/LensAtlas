"""US9274310B1/embodiment-7: miniature camera lens, 3 elements, 2.076 mm, f/2.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.076 / 2.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.17, 0.32, (1.544, 55.9)),  # 1: stop
    (3.1, 0.54, None),
    (-2.55, 0.74, (1.544, 55.9)),
    (-0.62, 0.03, None),
    (0.98, 0.26, (1.607, 26.6)),  # 5
    (0.43, 0.35, None),
    (INF, 0.61, (1.517, 64.2)),
    (INF, 0.23, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-7.2246, 6.2149e-01, -6.9337e-01, 1.501e+00, -9.2294e-01, -3.96e-02, 1.5917e-01, 0.0),
    2: (13.686, 1.0947e-01, 6.5161e-02, 1.1373e+00, -1.0081e+00, 7.9561e-01, -6.8065e-06, 0.0),
    3: (-4.3706, -3.7852e-02, -1.0806e+00, 1.0263e+00, 7.0516e-01, 7.0256e-01, -6.5012e-01, 0.0),
    4: (-3.4106, -5.4883e-01, 6.1699e-01, -1.1971e+00, 1.188e+00, -6.4657e-01, 6.1851e-01, 0.0),
    5: (-18.079, -5.2449e-01, 3.9594e-02, 4.6595e-01, -3.1272e-01, 5.0494e-02, -1.1235e-03, 0.0),
    6: (-4.1534, -4.1794e-01, 3.9702e-01, -2.6307e-01, 1.1131e-01, -2.3385e-02, 5.6122e-04, 2.3182e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9274310B1/embodiment-7")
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
