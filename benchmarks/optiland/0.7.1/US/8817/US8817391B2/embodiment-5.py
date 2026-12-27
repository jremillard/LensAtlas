"""US8817391B2/embodiment-5: miniature camera lens, 4 elements, 3.19 mm, f/2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 100.0
STOP = 1
EPD = 3.19 / 2.56

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.166, None),  # 1: stop
    (1.27, 0.437, (1.544, 55.9)),
    (-13.452, 0.085, None),
    (-6.275, 0.331, (1.639, 23.5)),
    (4.009, 0.655, None),  # 5
    (-4.484, 0.558, (1.53, 55.8)),
    (-0.976, 0.294, None),
    (-5.81, 0.3, (1.535, 55.7)),
    (1.314, 0.3, None),
    (INF, 0.2, (1.517, 64.2)),  # 10
    (INF, 0.1, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.239, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1686, 1.8699e-03, 5.1264e-02, -9.1431e-02, -7.1584e-02, 2.3824e-01, -1.4933e-01, 1.981e-02),
    3: (100.0, 6.9248e-02, -1.5517e-02, -4.4088e-01, 7.2971e-01, -2.6824e-02, 7.7065e-01, -2.347e+00),
    4: (-60.009, 1.3707e-01, -1.8007e-01, -9.0912e-02, 2.0492e-01, 7.4092e-01, 2.8705e-01, -2.0462e+00),
    5: (15.072, 1.7917e-01, -9.945e-02, -1.1193e-02, 1.9947e-01, 1.3528e-01, 6.4693e-02, -1.8298e-01),
    6: (7.8267, -1.2425e-02, -6.9141e-03, 5.8474e-02, -1.7541e-01, 2.415e-01, -1.5368e-01, 3.9318e-02),
    7: (-3.8974, -1.4334e-01, 1.3236e-01, -9.7482e-02, 5.5514e-02, 2.3555e-02, -1.4047e-02, -2.2876e-03),
    8: (-1.0, -1.4429e-01, 4.8225e-03, 9.1402e-02, -8.5491e-02, 4.4362e-02, -1.2316e-02, 1.3702e-03),
    9: (-8.352, -1.448e-01, 8.3068e-02, -4.1296e-02, 1.3954e-02, -3.6211e-03, 6.4906e-04, -5.6859e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8817391B2/embodiment-5")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
