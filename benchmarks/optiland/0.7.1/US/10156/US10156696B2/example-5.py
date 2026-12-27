"""US10156696B2/example-5: wide-angle lens, 10 elements, 6.158 mm, f/1.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 6.158 / 1.47

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.99105, 2.776, (1.717, 55.65)),  # 1
    (10.48858, 5.323, None),
    (-16640.40688, 2.0, (1.58313, 59.42)),
    (8.51464, 9.899, None),
    (76.50454, 4.562, (1.85001, 43)),  # 5
    (-21.20513, 0.484, None),
    (18.82334, 2.8, (1.84999, 32.72)),
    (11.16714, 1.685, None),
    (12.6438, 4.696, (1.51999, 51.25)),
    (21.69527, 5.278, None),  # 10
    (INF, 2.493, None),  # 11: stop
    (131.39214, 2.959, (1.85001, 43)),
    (-24.91579, 0.665, None),
    (26.35139, 1.0, (1.85001, 22.5)),
    (11.09715, 7.077, (1.56438, 62.52)),  # 15
    (-15.21968, 0.2, None),
    (-13.74413, 0.9, (1.85001, 22.5)),
    (-40.4068, 3.554, None),
    (18.85318, 3.825, (1.85001, 37.7)),
    (387.33998, 5.0, None),  # 20
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 0.669, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, -2.6826717e-04, 1.8523354e-03, -1.0660658e-03, 4.0265518e-04, -8.1210512e-05, 4.9364837e-06, 8.4067174e-07, -1.125528e-07, -6.0354058e-09, 1.8517661e-09, -3.6081193e-10, 6.8809452e-11, -1.7122569e-12, -1.3796144e-12, 2.0273566e-13, -1.0786098e-14, 1.4092009e-16, 3.80473e-18),
    4: (0.0, -1.5246593e-18, 1.5018533e-03, -8.3930733e-04, 2.4884196e-04, 1.2640843e-06, -1.9249018e-05, 2.5589491e-06, 6.1541397e-07, -1.4073858e-07, -9.0713915e-09, 3.7506731e-09, 8.6990718e-12, -5.6319117e-11, 1.7204671e-12, 4.5558839e-13, -2.317476e-14, -1.5440675e-15, 9.9244794e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10156696B2/example-5")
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
