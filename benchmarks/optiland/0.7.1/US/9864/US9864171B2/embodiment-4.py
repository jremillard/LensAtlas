"""US9864171B2/embodiment-4: miniature camera lens, 5 elements, 5.43 mm, f/2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 5.43 / 2.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.501, 0.938, (1.544, 55.9)),  # 1
    (20.561, 0.091, None),
    (INF, 0.05, None),  # 3: stop
    (11.837, 0.2, (1.65, 21.4)),
    (2.694, 0.225, None),  # 5
    (9.103, 0.908, (1.639, 23.5)),
    (7.117, 0.711, None),
    (-85.231, 0.552, (1.544, 55.9)),
    (3.772, 0.086, None),
    (33.31, 0.7, (1.639, 23.5)),  # 10
    (-51.026, 0.3, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.21294, 3.1247e-03, 6.2359e-03, -3.9445e-04, -1.3298e-03, 1.8566e-03, 0.0, 0.0),
    2: (87.422, -8.8861e-02, 2.2962e-01, -2.2481e-01, 1.0254e-01, -1.082e-02, -5.0918e-03, 0.0),
    4: (35.541, -2.7309e-01, 9.2683e-01, -1.2703e+00, 9.6339e-01, -3.7282e-01, 4.082e-02, 0.0),
    5: (1.7656, -2.6548e-01, 9.8791e-01, -1.3477e+00, 1.2262e+00, -4.6229e-01, 0.0, 0.0),
    6: (11.446, -9.9085e-02, 8.4677e-02, 2.6062e-01, -5.9796e-01, 6.0925e-01, -2.3486e-01, 0.0),
    7: (37.524, -4.4817e-02, 3.1081e-02, 4.7386e-02, -1.0297e-01, 1.1701e-01, -5.2777e-02, 0.0),
    8: (-90.0, -1.5622e-01, -5.3347e-02, 5.647e-02, -1.067e-03, 1.2946e-04, 2.6063e-04, -9.8232e-04),
    9: (1.1361, -1.3659e-01, 1.0838e-03, 4.1971e-02, -3.0126e-02, 1.0061e-02, -1.6228e-03, 7.6843e-05),
    10: (90.0, -9.0793e-02, 9.3259e-02, -4.9791e-02, 1.2831e-02, -2.0463e-03, 2.2459e-04, -2.8391e-05),
    11: (-84.0, -8.2599e-02, 5.8518e-02, -2.1863e-02, 3.7209e-03, -2.9155e-04, -5.5992e-06, 2.3872e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9864171B2/embodiment-4")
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
