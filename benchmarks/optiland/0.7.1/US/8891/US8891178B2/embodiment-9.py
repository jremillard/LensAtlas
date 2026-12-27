"""US8891178B2/embodiment-9: miniature camera lens, 4 elements, 4.83 mm, f/2.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial, IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.83 / 2.6

ROWS = [  # radius, thickness, (index, Abbe number) or index
    (67.2948, 0.498, (1.507, 15.69)),  # 1
    (-9.0071, 0.15, None),
    (INF, 0.266, None),  # 3: stop
    (-1.57646, 1.168, 1.537),
    (-7.5097, 0.15, None),  # 5
    (1.75136, 2.388, 1.537),
    (-1.98104, 0.351, None),
    (-1.01121, 1.03, 1.622),
    (-2.01376, 2.0, None),
    (INF, 0.55, 1.51),  # 10
    (INF, 1.424, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-10.0, 6.19246e-02, 1.08579e-02, -1.18517e-02, 6.65404e-03, 0.0, 0.0),
    2: (-10.0, 1.2911e-01, -1.69671e-02, 1.34437e-02, -2.35857e-03, 0.0, 0.0),
    4: (-3.24237, 7.12407e-02, -1.15906e-01, 8.80044e-02, -5.36583e-02, 1.22686e-02, -2.95524e-03),
    5: (-1.05262, -1.47859e-02, -2.52212e-02, 9.54154e-03, -2.23788e-03, 8.09643e-05, -2.0931e-05),
    6: (-2.66297, -7.33198e-03, 5.43922e-03, -1.46754e-03, 7.24853e-05, 0.0, 0.0),
    7: (-3.91057, 8.36212e-03, 2.31378e-03, -8.58323e-04, 7.08339e-05, 0.0, 0.0),
    8: (-1.85849, 3.44626e-02, -1.92032e-03, 3.34966e-04, -1.99488e-05, 0.0, 0.0),
    9: (-2.23851, 2.86259e-02, 1.61385e-03, 2.92661e-05, -2.10776e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8891178B2/embodiment-9")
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
