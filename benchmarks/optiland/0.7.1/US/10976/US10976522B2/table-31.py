"""US10976522B2/table-31: miniature camera lens, 5 elements, 9 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 9 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.767, 4.785, (1.55332, 71.7)),  # 1
    (5.076, 3.536, None),
    (-33.854, 3.374, (1.68893, 31.2)),
    (50.331, 4.289, None),
    (INF, 0.547, None),  # 5: stop
    (5.32, 1.738, (1.55332, 71.7)),
    (-6.108, 0.732, None),
    (85.462, 0.7, (1.80809, 22.8)),
    (6.679, 0.315, None),
    (8.614, 2.467, (1.55332, 71.7)),  # 10
    (-8.288, 2.072, None),
    (INF, 0.4, (1.5168, 64.2)),
    (INF, 0.045, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-1.0, 7.00905e-07, 5.65264e-06, -1.02244e-06, 4.54297e-08, -1.09151e-09, 9.71866e-12, 2.82733e-14, -6.07124e-16),
    2: (-1.0, -3.41674e-04, 7.93703e-05, -6.9004e-06, 9.07237e-07, -5.26223e-08, 9.69389e-10, 0.0, 0.0),
    3: (-1.0, 2.86031e-03, -9.24875e-05, -1.68689e-06, 8.75093e-08, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 2.35317e-03, -4.55561e-04, 2.98937e-05, 8.11515e-07, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -3.24229e-03, -3.07854e-04, -9.15142e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 2.37758e-03, -2.20321e-04, -1.43761e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -3.60292e-04, 1.34459e-03, -4.39174e-04, 6.25012e-05, -3.84598e-06, 0.0, 0.0, 0.0),
    11: (0.0, -2.05502e-02, 5.05222e-03, -7.41569e-04, 6.35498e-05, -2.51475e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10976522B2/table-31")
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
