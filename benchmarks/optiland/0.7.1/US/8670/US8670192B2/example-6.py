"""US8670192B2/example-6: camera lens, 5 elements, 4.48 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 4.48 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-11.4152, 1.196, (1.58913, 61.1)),  # 1
    (3.9272, 1.7728, None),
    (6.7094, 3.486, (1.883, 40.8)),
    (-9.6591, 0.1243, None),
    (INF, 1.6734, None),  # 5: stop
    (-3.4475, 0.7, (1.61396, 25.5)),
    (4.7314, 0.15, None),
    (4.1986, 1.9081, (1.53389, 56)),
    (-5.1062, 0.2, None),
    (4.1916, 1.4002, (1.53389, 56)),  # 10
    (85.0, 4.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.3076, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.9478181e-03, -1.8432237e-04, -3.2377537e-04, -3.1452938e-05, 3.8022394e-05, 2.4576833e-05, -3.6418063e-05, -3.6185825e-06),
    7: (-1.0, -1.4104309e-03, -1.5237875e-03, -1.6840365e-04, 8.337483e-05, -4.6956476e-05, -1.6979639e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 1.2209421e-03, 3.7204363e-03, 1.2333169e-05, -5.997769e-05, -1.7092366e-05, 5.5820704e-06, -1.1407915e-05, 7.7194179e-06),
    9: (-6.247, -2.5453386e-03, -1.1340166e-03, -1.8154947e-04, 2.2537805e-04, 2.7874529e-05, 7.8546738e-05, 0.0, 0.0),
    10: (-1.0, -1.7684863e-03, 2.40521e-04, 9.3819857e-05, 3.7850749e-06, 1.6777153e-05, 4.0132601e-05, 0.0, 0.0),
    11: (-1.0, 2.2782649e-03, -4.9600831e-05, -1.4738933e-04, -8.0460043e-05, 2.958025e-05, 8.0292021e-05, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
