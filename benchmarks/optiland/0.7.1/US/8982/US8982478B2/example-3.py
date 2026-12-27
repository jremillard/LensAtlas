"""US8982478B2/example-3: miniature camera lens, 5 elements, 4.21 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.6188, 0.725, (1.54488, 54.87)),
    (76.0068, 0.117, None),
    (-12.2095, 0.322, (1.63351, 23.63)),
    (4.1487, 0.29, None),  # 5
    (2.9313, 0.311, (1.53391, 55.89)),
    (4.3759, 0.513, None),
    (-3.0842, 0.365, (1.61399, 25.48)),
    (-4.2231, 0.129, None),
    (1.1536, 0.487, (1.53391, 55.89)),  # 10
    (1.0541, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.686, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-23.0815, -2.50066e-02, 8.24533e-01, -8.30524e-01, 1.38744e+00, -1.58256e+01, 6.16694e+01, -1.17746e+02, 1.19155e+02, -5.35288e+01, 2.53061e+00, -1.2648e+01, 3.0824e+01, -1.98714e+01, 4.23842e+00),
    3: (-6946.7, -1.24651e-02, -9.65413e-03, 3.3907e-01, -1.93901e+00, 4.09619e+00, -3.48098e+00, 1.36428e+00, -5.36061e+00, 1.10799e+01, -6.52196e+00, -2.15734e+00, 2.82512e+00, 3.09973e-01, -6.10098e-01),
    4: (-92.5318, 5.61537e-03, -4.83347e-02, -1.1668e-01, 1.85709e+00, -7.51091e+00, 1.43604e+01, -1.05118e+01, -3.03415e+00, -6.13093e-01, 2.31587e+01, -2.77687e+01, 9.72748e+00, 1.92838e+00, -1.43792e+00),
    5: (-1.160568, 3.41394e-02, -2.24492e-01, 6.03668e-01, -8.58678e-01, 5.5983e-01, 5.34062e-01, -1.03118e+00, 7.42587e-01, -1.87251e+00, 3.04566e+00, -1.63523e+00, -2.73043e-01, 6.818e-01, -2.6194e-01),
    6: (-80.758, -7.1836e-02, 9.09845e-01, -2.66736e+00, 3.74869e+00, -3.25249e+00, 1.54662e+00, -1.48394e+00, 4.98099e+00, -5.92087e+00, -8.41732e-02, 4.81137e+00, -3.49593e+00, 1.12499e+00, -2.08104e-01),
    7: (-42.2637, 2.22371e-02, -1.31216e-01, 8.39061e-01, -1.99082e+00, 1.0855e+00, 6.80148e-01, 6.059e-01, -2.48521e+00, 9.99903e-01, 7.49706e-01, -4.23857e-01, 7.38633e-02, -1.9571e-01, 1.06071e-01),
    8: (-87.5094, -1.59372e-01, 7.27964e-01, -1.07422e+00, 1.18665e+00, -6.92677e-01, -8.98719e-01, 8.96428e-01, 1.01173e+00, -1.1658e+00, -3.36096e-01, 6.92881e-01, -1.66863e-01, -4.64195e-02, 1.82721e-02),
    9: (-21.1883, -2.91632e-02, -4.57578e-01, 1.66879e+00, 2.19921e-01, -7.70032e+00, 1.44666e+01, -1.40306e+01, 9.87604e+00, -8.98558e+00, 1.06707e+01, -9.53724e+00, 5.18913e+00, -1.53799e+00, 1.90728e-01),
    10: (-36.5986, 5.91101e-01, -7.85912e-01, -1.53963e-01, 8.77827e-01, -5.54387e-01, -1.9358e-01, 3.50534e-01, -1.14058e-01, 1.96864e-02, -2.05452e-02, 6.18017e-03, 2.35002e-03, -1.17051e-03, 1.08458e-04),
    11: (-4.642, 2.49563e-01, -1.39289e+00, 3.47532e+00, -5.43179e+00, 5.00594e+00, -2.42302e+00, 3.07306e-01, 1.43175e-01, 8.79535e-02, -1.39558e-01, 5.22153e-02, -4.83535e-03, -1.24946e-03, 2.34438e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8982478B2/example-3")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
