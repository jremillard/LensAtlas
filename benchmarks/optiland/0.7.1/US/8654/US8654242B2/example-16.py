"""US8654242B2/example-16: miniature camera lens, 5 elements, 3.833 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.833 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (2.564, 0.602, (1.5447, 56.15)),
    (-5.743, 0.05, None),
    (2.629, 0.3, (1.632, 23.41)),
    (1.361, 0.646, None),  # 5
    (13.428, 1.022, (1.48749, 70.24)),
    (-2.149, 0.321, None),
    (-1.822, 0.5, (1.5447, 56.15)),
    (-0.97, 0.05, None),
    (4.628, 0.5, (1.5447, 56.15)),  # 10
    (0.782, 0.6, None),
    (INF, 0.3, (1.51633, 64.14)),
    (INF, 0.308, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.9608, -9.5983e-03, 3.0883e-02, -7.2346e-02, 2.1025e-02, 9.7897e-02, -9.4586e-02),
    3: (28.353, 6.7644e-02, -4.5061e-02, 3.5817e-02, 1.0007e-01, -2.2152e-01, 1.3391e-01),
    4: (-1.148, -7.1235e-02, 4.9735e-02, -2.834e-03, 4.1054e-03, -1.8562e-02, 9.5533e-03),
    5: (-3.6224, 2.5104e-03, 3.5539e-02, -2.8851e-02, 3.3679e-02, -2.5969e-02, 7.9555e-03),
    6: (13.124, 3.5815e-03, -1.1575e-02, 1.0775e-02, -3.2982e-03, 5.009e-04, 5.2062e-05),
    7: (-0.08908, -1.0322e-03, 3.5342e-03, 2.1631e-03, 1.186e-03, -1.1543e-03, 3.6606e-04),
    8: (-0.074417, 1.0774e-02, 2.4251e-02, 3.6871e-03, -2.3051e-03, -3.3478e-05, 1.1078e-04),
    9: (-5.2109, -9.3123e-02, 5.2849e-02, -8.8602e-03, 1.5215e-03, -3.25e-04, 2.3073e-05),
    10: (-26.162, -1.2474e-01, 2.4088e-02, 1.5485e-03, -1.0023e-03, 1.994e-04, -2.0374e-05),
    11: (-4.8524, -6.2489e-02, 1.8591e-02, -4.443e-03, 6.3562e-04, -4.2279e-05, 7.4025e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8654242B2/example-16")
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
