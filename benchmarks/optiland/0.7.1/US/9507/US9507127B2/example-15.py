"""US9507127B2/example-15: camera lens, 7 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 4.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.2458, 1.196, (1.5891, 61.1)),  # 1
    (3.6265, 2.5171, None),
    (-14.5774, 3.5001, (1.9037, 31.3)),
    (-7.5244, 0.291, None),
    (12.7833, 2.7, (1.5316, 55.5)),  # 5
    (-9.6384, 0.2, None),
    (INF, 0.7499, None),  # 7: stop
    (-6.971, 0.8, (1.6335, 23.6)),
    (8.4963, 0.6, None),
    (20.5762, 3.0, (1.5316, 55.5)),  # 10
    (-8.4978, 0.1072, None),
    (6.6165, 3.85, (1.5891, 61.1)),
    (-9.8612, 0.9829, None),
    (-11.8091, 0.8502, (1.6335, 23.6)),
    (INF, 0.7, None),  # 15
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 2.29905, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-0.27047827, -7.4813348e-04, -1.8441405e-05, 2.0277048e-06, -8.5396369e-09, 2.3880255e-09, 1.6319156e-09, 7.8269198e-10, -4.5375066e-11, -1.4529089e-12),
    6: (3.9312325, 2.6939532e-03, -3.4683428e-04, 1.6177263e-05, 5.3960643e-07, 1.0287882e-07, 9.7803019e-09, -1.7574842e-09, -7.4886527e-11, 1.1617299e-11),
    8: (-17.929009, 2.827831e-03, -3.7452085e-04, 1.1131976e-05, 1.444004e-06, 9.3498955e-08, -2.3125675e-08, -8.9450205e-10, 5.0833882e-10, -4.1311169e-11),
    9: (-1.0, 7.4775026e-04, 5.2796034e-04, -7.503544e-06, 2.1662263e-07, -2.8519482e-08, -7.7133392e-09, 5.6755554e-10, 4.560006e-11, -1.4639276e-11),
    10: (0.0, -5.6135718e-03, 9.8694499e-04, -3.4444714e-05, 8.172606e-07, -2.7151055e-08, 5.4528596e-10, -1.7980896e-11, 9.0843384e-11, -2.4286307e-12),
    11: (-2.2813847, -1.2993216e-03, -2.3926381e-05, 1.2266901e-06, -1.5497796e-07, -3.2993532e-09, -1.0009943e-09, -5.0123124e-11, -2.2792376e-12, 1.3811504e-12),
    14: (10.504193, -1.9206224e-03, -4.9332286e-05, 4.4667401e-06, -4.260297e-07, 4.0393414e-08, 1.5241597e-08, -2.2766319e-09, 4.3260163e-11, 4.681529e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9507127B2/example-15")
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
