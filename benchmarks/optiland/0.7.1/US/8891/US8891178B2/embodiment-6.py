"""US8891178B2/embodiment-6: miniature camera lens, 4 elements, 6.03 mm, f/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.03 / 2.5

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (3.0696, 0.3, (1.544, 47.53)),  # 1
    (3.363, 0.207, None),
    (INF, 0.435, None),  # 3: stop
    (-1.11825, 0.467, 1.544),
    (-2.25604, 0.07, None),  # 5
    (1.39554, 1.524, 1.544),
    (-6.3988, 0.28, None),
    (-2.47912, 1.714, 1.64),
    (-9.5795, 2.0, None),
    (INF, 0.4, 1.51),  # 10
    (INF, 1.567, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-6.25644, 2.76923e-03, -9.6276e-03, -7.71492e-03, 3.3367e-04, 0.0, 0.0),
    2: (-10.0, 2.47934e-02, -1.95494e-02, 1.39003e-03, -3.63123e-03, 0.0, 0.0),
    4: (-5.30569, 3.34829e-02, -3.76151e-02, 3.59165e-02, -2.64029e-02, 1.22686e-02, -2.95524e-03),
    5: (-9.71601, -1.45729e-02, -2.82711e-02, 2.22065e-02, -8.83879e-03, 1.62802e-03, -2.09311e-05),
    6: (-4.94664, 2.27767e-02, -8.0132e-03, 9.6284e-04, -9.05827e-05, 0.0, 0.0),
    7: (-1.0, 2.0812e-02, 2.93582e-03, -2.07874e-03, 1.0169e-04, 0.0, 0.0),
    8: (-3.33701, 2.93802e-02, 2.48592e-03, -1.17663e-03, 2.43582e-06, 0.0, 0.0),
    9: (-1.0, 2.64225e-02, 2.35092e-04, 8.60373e-06, -4.13669e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-6")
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
        if isinstance(glass, tuple):
            glass = AbbeMaterial(*glass, model="buchdahl")
        elif glass:
            glass = IdealMaterial(glass)
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=glass or "air",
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
