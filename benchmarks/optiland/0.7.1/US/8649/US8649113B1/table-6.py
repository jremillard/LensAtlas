"""US8649113B1/table-6: miniature camera lens, 5 elements, 1.68 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.68 / 1.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.523, 0.212, (1.634, 23.8)),  # 1
    (1.15, 0.11, None),
    (INF, -0.06, None),  # 3: stop
    (0.989, 0.423, (1.566, 61.1)),
    (-5.785, 0.207, None),  # 5
    (-1.764, 0.2, (1.634, 23.8)),
    (9.801, 0.065, None),
    (-2.393, 0.466, (1.544, 55.9)),
    (-0.548, 0.03, None),
    (1.126, 0.376, (1.535, 56.3)),  # 10
    (0.49, 0.4, None),
    (INF, 0.145, (1.517, 64.2)),
    (INF, 0.166, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-5.6495, -8.4024e-02, 9.3628e-01, -4.405e+00, 9.8354e+00, -5.5437e+00, 0.0, 0.0),
    2: (-8.7155, -1.4275e-01, -4.8681e-01, 1.9264e+01, -1.1734e+02, 2.9842e+02, 0.0, 0.0),
    4: (-7.3605, 1.5757e-01, -9.2219e-01, 1.388e+00, 6.5949e+00, 1.9939e-05, 0.0, 0.0),
    5: (2.8962, -8.4685e-01, 7.6116e-01, -1.365e+01, 3.3102e+01, 1.9924e-05, 0.0, 0.0),
    6: (-9.4514, -2.5335e+00, 3.7733e+00, -4.8117e+01, 2.4757e+02, -3.4474e+02, 0.0, 0.0),
    7: (-30.0, -1.2027e+00, 1.4241e+00, -9.8271e-01, 7.7164e-01, -1.3412e-01, 0.0, 0.0),
    8: (9.0796, 3.7949e-01, -2.8423e+00, 1.521e+01, -5.1702e+01, 1.1228e+02, -1.4167e+02, 8.2318e+01),
    9: (-1.8525, -3.7972e-01, -1.0438e-01, 2.792e+00, -4.9822e+00, 2.5001e+00, 1.3873e+01, -1.6218e+01),
    10: (-1.7084, -1.3366e+00, 2.6365e+00, -3.6904e+00, 3.6529e+00, -2.3332e+00, 8.5449e-01, -1.3607e-01),
    11: (-3.2981, -7.3563e-01, 1.4589e+00, -2.0618e+00, 1.878e+00, -1.0513e+00, 3.2352e-01, -4.1413e-02),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8649113B1/table-6")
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
