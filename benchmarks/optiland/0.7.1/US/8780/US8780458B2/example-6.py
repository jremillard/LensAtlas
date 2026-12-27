"""US8780458B2/example-6: miniature camera lens, 5 elements, 3.91 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.91 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.677, 0.51, (1.5447, 56.2)),  # 1
    (23.575, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (1.877, 0.1, (1.632, 23.4)),
    (1.236, 0.8, None),  # 5
    (31.525, 0.26, (1.632, 23.4)),
    (4.618, 0.15, None),
    (-14.053, 0.66, (1.7725, 49.6)),
    (-2.169, 1.3, None),
    (2.699, 0.39, (1.5447, 56.2)),  # 10
    (1.208, 0.5, None),
    (INF, 0.15, (1.5163, 64.1)),
    (INF, 0.11076, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A40
    1: (1.3752, -1.7889e-02, -1.5015e-02, 6.7335e-03, -1.1688e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-50.0, 5.4575e-02, 1.1811e-02, -4.224e-02, 4.9923e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-15.073, -8.4037e-03, 5.4088e-02, -7.445e-02, -2.6884e-02, 3.3683e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.8347, 2.9425e-02, 1.0431e-01, -1.1814e-01, 5.6857e-03, 4.6326e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-15.382, -1.6205e-01, 4.7001e-02, -3.1089e-02, -3.4682e-04, 8.2125e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-49.711, -1.0081e-01, 2.319e-02, -7.8746e-03, -1.6069e-03, 1.9213e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (43.453, -3.4816e-02, 1.3118e-02, 5.2479e-03, -1.2206e-03, -5.657e-05, -3.3612e-06, -8.2505e-07, 1.5746e-07, 1.6404e-07, 6.0583e-08, 1.5322e-08, 1.6557e-09, -1.29e-09, -6.101e-10, -2.125e-10, -9.8958e-11, 4.7061e-11, 5.6875e-12, 3.08e-14),
    9: (-7.0732, -1.0283e-01, 5.4947e-02, -3.1765e-02, 1.7008e-02, -3.3673e-03, -2.3836e-05, 4.6714e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-26.867, -1.8157e-01, 6.4804e-02, -9.8283e-03, -1.2382e-05, 1.608e-04, -1.1765e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.0753, -8.6272e-02, 3.0916e-02, -7.7747e-03, 1.2637e-03, -1.2582e-04, 5.645e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8780458B2/example-6")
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
