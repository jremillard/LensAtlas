"""US9753254B2/embodiment-5: miniature camera lens, 4 elements, 6.47 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 6.47 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.495, None),  # 1: stop
    (1.569, 0.958, (1.544, 55.9)),
    (-9.637, 0.317, None),
    (-2.119, 0.294, (1.639, 23.5)),
    (12.159, 1.344, None),  # 5
    (-9.42, 0.517, (1.639, 23.5)),
    (-2.291, 0.05, None),
    (-12.233, 0.25, (1.544, 55.9)),
    (2.761, 0.329, None),
    (INF, 0.48, (1.517, 64.2)),  # 10
    (INF, 1.453, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.1221, 3.4627e-02, 7.2741e-03, 1.1113e-03, 8.4353e-04, 4.1656e-04, 0.0),
    3: (-54.636, 2.3842e-02, 3.2213e-04, -5.1494e-03, 2.5889e-03, -7.775e-04, 0.0),
    4: (0.44526, 3.3839e-01, -3.4703e-01, 2.7769e-01, -1.3768e-01, 2.8331e-02, 0.0),
    5: (1.1238, 3.3679e-01, -2.4682e-01, 1.8838e-01, -4.1481e-02, -5.3277e-03, 2.961e-02),
    6: (32.075, 3.8734e-02, -6.5284e-02, 1.4654e-02, -1.6744e-02, -1.5571e-03, 2.7566e-03),
    7: (-19.703, -6.7952e-02, -1.9927e-02, -7.9869e-03, 7.4456e-03, 4.8155e-04, -8.4651e-04),
    8: (-12.743, -2.4126e-01, 9.3749e-02, 1.5999e-02, -3.7951e-03, -9.9451e-04, -1.4319e-04),
    9: (-39.165, -1.6336e-01, 1.1366e-01, -2.1476e-02, -4.7862e-03, 1.3827e-03, 3.0361e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9753254B2/embodiment-5")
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
