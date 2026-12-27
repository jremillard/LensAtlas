"""US9857559B2/embodiment-7: miniature camera lens, 6 elements, 7.34 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.34 / 2.65

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.894, 0.872, (1.535, 56.3)),  # 1
    (-11.754, 0.03, None),
    (INF, 0.024, None),  # 3: stop
    (-77.548, 0.23, (1.614, 25.6)),
    (2.487, 0.317, None),  # 5
    (5.5, 0.34, (1.535, 56.3)),
    (4.597, 0.241, None),
    (11.705, 0.468, (1.608, 25.7)),
    (-8.638, 0.179, None),
    (1.714, 0.23, (1.544, 55.9)),  # 10
    (1.259, 2.748, None),
    (-2.638, 0.304, (1.535, 56.3)),
    (-4.037, 0.3, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.248, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.13548, -1.3365e-03, -7.3293e-03, 1.1371e-02, -1.1736e-02, 6.1517e-03, -1.5286e-03),
    2: (-1.0, -1.5478e-02, 5.0418e-02, -9.7175e-03, -2.2992e-02, 1.5264e-02, -2.9579e-03),
    4: (-50.0, -6.7159e-02, 1.2146e-01, -6.3978e-02, -1.8916e-03, 1.3861e-02, -3.2776e-03),
    5: (-4.783, -7.5782e-03, 7.477e-02, -4.2395e-02, 1.177e-02, 3.9561e-03, 7.136e-04),
    6: (-1.0, -4.367e-02, 2.9576e-02, -2.9239e-03, 5.8726e-03, -1.3121e-03, -5.4848e-04),
    7: (-14.447, -4.3815e-02, -1.9454e-02, 2.354e-02, 2.34e-03, -6.7124e-03, -5.8719e-04),
    8: (-34.725, 6.9614e-02, -1.3617e-01, 8.6542e-02, -4.7114e-02, 1.813e-02, -4.6189e-03),
    9: (20.0, 5.5e-02, -9.3344e-02, 2.5083e-02, -2.5731e-03, 2.8081e-03, -1.3237e-03),
    10: (-5.0891, -2.3314e-01, 3.0438e-02, 4.7505e-04, -1.3566e-03, 9.2896e-03, -4.6847e-03),
    11: (-3.9429, -1.6325e-01, 5.0934e-02, 1.4832e-02, -7.2769e-03, -8.1351e-04, 4.9716e-04),
    12: (-5.6805, -5.1096e-02, 1.1568e-02, -2.2538e-03, 2.8861e-05, 1.3986e-04, -1.6635e-05),
    13: (-3.3676, -3.5467e-02, 5.9971e-03, -1.7044e-03, 3.7451e-04, -4.8938e-05, 5.0114e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9857559B2/embodiment-7")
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
