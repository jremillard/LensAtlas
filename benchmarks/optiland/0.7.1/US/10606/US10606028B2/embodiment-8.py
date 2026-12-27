"""US10606028B2/embodiment-8: wide-angle lens, 6 elements, 1.079 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 1.079 / 1.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.646617, 0.297505, (1.535218, 56.11525)),  # 1
    (0.615294, 1.045613, None),
    (4.093272, 0.69819, (1.650958, 21.51361)),
    (-23.4825, 0.181033, None),
    (INF, -0.02103, None),  # 5: stop
    (1.622384, 0.671902, (1.535218, 56.11525)),
    (-1.56003, 0.19213, None),
    (-2.08248, 0.239584, (1.650958, 21.51361)),
    (2.051802, 0.064112, None),
    (1.778855, 0.864169, (1.690034, 52.75338)),  # 10
    (-1.77886, 0.06284, None),
    (1293.641, 0.367599, (1.650958, 21.51361)),
    (13.15106, 0.497214, None),
    (INF, 0.21, (1.523303, 54.5172)),
    (INF, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-5.20329, -2.0890496e-02, -8.547e-05, 3.81573e-04),
    2: (-0.88363, 1.1019998e-01, 6.8397641e-02, -8.1337389e-02),
    3: (2.730225, -5.424443e-03, 2.9410171e-02, -3.664276e-03),
    4: (0.0, -6.7845007e-02, 1.9521867e-01, -2.9388145e-02),
    6: (-2.18648, -5.8733689e-02, 2.5167846e-01, -1.354347e-01),
    7: (-1.27429, 3.1564678e-02, -2.3215176e-02, -3.3612758e-02),
    8: (-14.6866, -4.813096e-02, -1.5556483e-02, -2.4700985e-01),
    9: (-10.2337, 1.6957704e-01, -2.5374781e-01, 1.4029061e-01),
    10: (-1.05833, -2.2430788e-02, -1.0922089e-02, 1.5713401e-02),
    11: (-1.05833, 2.2430788e-02, 1.0922089e-02, -1.5713401e-02),
    12: (1822571.0, -2.7177759e-01, 1.7454504e-01, -6.6384522e-02),
    13: (-19.1277, -1.6850935e-01, 1.9919815e-01, -3.6024266e-02),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10606028B2/embodiment-8")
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
