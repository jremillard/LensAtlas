"""US12724236B2/embodiment-2: miniature camera lens, 8 elements, 6.852 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.852 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.624, 0.946, (1.5343, 55.656)),  # 1
    (13.025, 0.241, None),
    (INF, -0.202, None),  # 3: stop
    (4.663, 0.331, (1.68061, 18.453)),
    (3.064, 0.558, None),  # 5
    (-22.157, 0.306, (1.5343, 55.656)),
    (-19.738, 0.103, None),
    (16.971, 0.434, (1.6142, 25.592)),
    (11.597, 0.073, None),
    (47.746, 0.432, (1.5343, 55.656)),  # 10
    (-29.486, 0.288, None),
    (3.865, 0.426, (1.588, 28.269)),
    (3.843, 0.72, None),
    (30.734, 1.273, (1.5343, 55.656)),
    (-2.483, 0.306, None),  # 15
    (-4.628, 0.749, (1.5343, 55.656)),
    (2.595, 0.428, None),
    (INF, 0.21, (1.5231, 54.49)),
    (INF, 0.64, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.005970318, -5.1386e-04, 3.79e-03, -8.27267e-03, 9.91487e-03, -7.41046e-03, 3.43e-03, -9.66e-04, 1.5e-04, -9.95e-06),
    2: (0.277690935, -3.542029e-02, 6.382477e-02, -7.648724e-02, 6.2728111e-02, -3.547862e-02, 1.3456959e-02, -3.27e-03, 4.6e-04, -2.86e-05),
    4: (-0.11739976, -3.850926e-02, 5.5888189e-02, -5.284092e-02, 3.0397165e-02, -5.96848e-03, -3.83309e-03, 2.94e-03, -7.76e-04, 7.54e-05),
    5: (0.911638257, -1.142313e-02, -3.7159e-04, 3.3038466e-02, -6.81e-02, 7.7644324e-02, -5.259533e-02, 2.1e-02, -4.55e-03, 4.08e-04),
    6: (147.872187, -2.2879e-04, 4.476255e-03, -2.165868e-02, 4.2758352e-02, -4.859952e-02, 3.45e-02, -1.5e-02, 3.68e-03, -3.88e-04),
    7: (-14.5248223, 5.6e-05, 8.248989e-03, -3.814713e-02, 6.5679281e-02, -6.52709e-02, 4.07e-02, -1.56e-02, 3.35e-03, -3.1e-04),
    8: (0.0, 2.223933e-02, 2.4059551e-02, -5.833109e-02, 7.8025879e-02, -6.44542e-02, 3.34e-02, -1.06e-02, 1.87e-03, -1.41e-04),
    9: (0.0, 2.223933e-02, 2.4059551e-02, -5.833109e-02, 7.8025879e-02, -6.44542e-02, 3.3420267e-02, -1.06e-02, 1.87e-03, -1.41e-04),
    10: (0.0, -4.42548e-03, 3.8116033e-02, -7.21e-02, 6.6710023e-02, -3.585126e-02, 1.18e-02, -2.32e-03, 2.53e-04, -1.17e-05),
    11: (0.0, -5.52729e-03, 1.5331895e-02, -1.645371e-02, 9.190032e-03, -2.7267e-03, 3.28263e-04, 2.55e-05, -1.07e-05, 7.95e-07),
    12: (-0.69711133, -4.726053e-02, 1.746523e-02, -7.90636e-03, 2.196705e-03, -2.396e-04, -6.97e-05, 3.18e-05, -5.06e-06, 2.99e-07),
    13: (-1.48413597, -3.776508e-02, 9.688479e-03, -2.55213e-03, 3.51884e-04, 4.32e-06, -7e-06, 5.78e-07, 1.06e-08, -2.03e-09),
    14: (-98.4194844, 1.261657e-03, -1.7644e-03, -9.0309e-04, 8.74657e-04, -3.3074e-04, 6.75e-05, -7.74e-06, 4.68e-07, -1.16e-08),
    15: (-1.10530355, 5.7024289e-02, -2.46293e-02, 6.831321e-03, -1.16848e-03, 1.25e-04, -8.16e-06, 2.92e-07, -3.87e-09, -2.53e-11),
    16: (-1.66750197, 1.410473e-03, -1.117943e-02, 3.706994e-03, -5.614e-04, 4.97e-05, -2.73e-06, 9.22e-08, -1.76e-09, 1.45e-11),
    17: (-9.14926454, -1.781606e-02, 3.359641e-03, -5.3463e-04, 6.29e-05, -5.06e-06, 2.58e-07, -7.72e-09, 1.21e-10, -7.5e-13),
    18: (0.0, -2.223933e-02, 2.4059551e-02, -5.833109e-02, 7.8025879e-02, -6.44542e-02, 3.34e-02, -1.06e-02, 1.87e-03, -1.41e-04),
    19: (0.0, -2.223933e-02, 2.4059551e-02, -5.833109e-02, 7.8025879e-02, -6.44542e-02, 3.3420267e-02, -1.06e-02, 1.87e-03, -1.41e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724236B2/embodiment-2")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
