"""US7889441B2/table-9: miniature camera lens, 4 elements, 4.943 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.943 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.0915, 1.32, (1.6935, 53.2)),  # 1: stop
    (-3.3684, 0.1963, None),
    (-17.5255, 0.7196, (1.73688, 26.7)),
    (3.4541, 0.4965, None),
    (1959.24, 1.4895, (1.54353, 56.2)),  # 5
    (-2.0132, 0.5224, None),
    (-1111.2229, 0.7349, (1.54353, 56.2)),
    (1.8741, 0.3, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 0.7119, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.7995, -1.49322e-02, -5.00245e-03, -8.61103e-04, -8.55355e-04, 0.0),
    2: (1.1685, -3.83857e-04, -2.56597e-03, -1.65914e-03, 0.0, 0.0),
    4: (0.0, -2.98774e-03, 3.90412e-04, 0.0, 0.0, 0.0),
    5: (-7856527.4, 7.90925e-03, -1.07356e-02, 6.471e-03, -1.16744e-03, 0.0),
    6: (-7.27, -6.73281e-02, 3.74893e-02, -1.7493e-02, 4.94359e-03, -4.87358e-04),
    7: (-2154503.9, -6.81047e-02, 4.09038e-03, 1.72016e-03, -1.76728e-04, 0.0),
    8: (-4.4142, -4.42903e-02, 8.47493e-03, -1.28566e-03, 1.02141e-04, -3.24247e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7889441B2/table-9")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
