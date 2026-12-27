"""US8786962B2/embodiment-7: miniature camera lens, 5 elements, 4.17 mm, f/2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.17 / 2.68

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.49052, 0.535, (1.544, 55.9)),  # 1
    (11.3447, 0.024, None),
    (INF, 0.138, None),  # 3: stop
    (5.0383, 0.24, (1.65, 21.4)),
    (1.92066, 0.278, None),  # 5
    (10.7185, 0.302, (1.544, 55.9)),
    (-5.5433, 0.433, None),
    (-0.88736, 0.31, (1.65, 21.4)),
    (-1.09996, 0.174, None),
    (2.13748, 0.834, (1.544, 55.9)),  # 10
    (1.76971, 0.6, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.669, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.0891881, -1.45923e-04, 1.46177e-02, -9.90863e-02, 1.88259e-01, -1.76757e-01, 1.58427e-02, 0.0),
    2: (14.3813, -8.95172e-02, 1.11069e-01, -1.27617e-01, -8.31143e-03, 4.63379e-03, -9.53415e-03, 0.0),
    4: (-30.8855, -2.38189e-01, 4.70202e-01, -4.86426e-01, 1.84201e-01, -6.53358e-03, 1.59569e-02, 0.0),
    5: (-9.11883, -8.77122e-02, 3.6348e-01, -3.50528e-01, 1.83149e-01, -3.03684e-03, -1.27106e-02, 0.0),
    6: (6.31914, -7.28043e-02, -1.1782e-01, 2.32441e-01, -1.37611e-02, -2.76493e-01, 3.4561e-01, -1.5563e-01),
    7: (-100.0, -1.16543e-02, -1.21713e-01, 1.74005e-01, -3.38514e-02, 6.0874e-04, -1.21573e-04, 0.0),
    8: (-3.12546, 1.33213e-01, -4.13368e-01, 4.56605e-01, -1.52961e-01, 1.04554e-02, -8.71482e-03, 1.13378e-03),
    9: (-0.603471, 1.78302e-01, -1.2929e-01, 4.24363e-02, 6.03616e-02, -7.83495e-03, -2.04677e-02, 5.30016e-03),
    10: (-15.2369, -1.62722e-01, 5.33346e-02, -1.1898e-02, 1.6176e-03, 5.32736e-04, -1.68605e-04, 3.27236e-06),
    11: (-9.16412, -8.59039e-02, 2.64668e-02, -8.12118e-03, 1.56054e-03, -1.76515e-04, 7.63434e-06, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US8786962B2/embodiment-7")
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
