"""US11209620B2/embodiment-3: miniature camera lens, 6 elements, 3.484 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.484 / 2
HALF_FIELD = 40.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.12, None),  # 1: stop
    (1.921, 0.215, (1.9591, 17.47)),
    (1.592, 0.035, None),
    (1.761, 0.475, (1.788, 47.37)),
    (5.785, 0.211, None),  # 5
    (3.732, 0.22, (1.6613, 20.37)),
    (3.672, 0.23, None),
    (-7.615, 0.462, (1.5352, 56.09)),
    (-2.242, 0.231, None),
    (-0.871, 0.405, (1.6613, 20.37)),  # 10
    (-1.435, 0.035, None),
    (1.528, 1.055, (1.5352, 56.09)),
    (1.584, 0.816, None),
    (INF, 0.21, (1.5168, 64.17)),
    (INF, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.33018, -1.0713e-01, -2.4952e-02, -1.616e-02, 1.3487e-02, -4.9054e-02, 5.726e-02, -1.9779e-02),
    3: (-2.5943, -1.6331e-01, 1.8617e-01, -1.2997e-01, -2.7272e-01, 1.4368e-01, 3.3446e-01, -2.4725e-01),
    4: (1.3329, -1.3909e-01, 2.9005e-01, -1.898e-01, -1.695e-01, 1.1399e-01, 1.7601e-01, -1.5274e-01),
    5: (-26.106, -5.195e-02, 5.1582e-02, 5.1028e-02, 3.0179e-02, -1.0208e-01, -1.7914e-01, 1.6572e-01),
    6: (-11.374, -2.2024e-01, -2.5009e-02, 4.9564e-03, 6.2664e-02, -1.6368e-03, -1.6235e-01, 1.7482e-01),
    7: (-20.037, -1.043e-01, -3.3834e-02, 8.093e-02, 1.1285e-01, -6.326e-02, -1.1142e-01, 1.3339e-01),
    8: (0.0, -1.1461e-01, 5.3786e-02, 1.6561e-02, 3.8723e-02, 1.8876e-02, -5.2869e-02, -2.3367e-02),
    9: (1.945, -6.0469e-02, 2.9024e-02, 3.2646e-02, 1.2742e-02, 2.2088e-03, -1.6502e-03, -9.7912e-03),
    10: (-4.4057, -7.6002e-02, -4.5137e-03, -2.1056e-03, 2.297e-03, 4.8995e-03, -1.2608e-03, -4.938e-04),
    11: (-3.1195, 1.017e-02, -2.258e-02, 2.8357e-03, 1.7295e-03, 8.053e-04, 3.0167e-04, -2.2829e-04),
    12: (-10.006, -8.9509e-02, 1.5479e-02, 1.0163e-05, -1.2689e-04, 1.1033e-07, -4.1161e-06, 7.5129e-07),
    13: (-5.4181, -4.2838e-02, 8.4757e-03, -1.2722e-03, 7.4917e-05, -1.4777e-06, 1.0909e-07, -1.1613e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11209620B2/embodiment-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
