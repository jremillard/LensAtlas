"""US8498061B2/example-1: miniature camera lens, 5 elements, 4.32 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.32 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (1.699, 0.63, (1.5447, 56.2)),
    (-12.145, 0.05, None),
    (3.731, 0.28, (1.6347, 23.9)),
    (1.483, 0.62, None),  # 5
    (111.675, 0.29, (1.6347, 23.9)),
    (INF, 0.36, None),
    (-6.238, 0.84, (1.5447, 56.2)),
    (-1.174, 0.28, None),
    (-8.341, 0.45, (1.5305, 55.7)),  # 10
    (1.499, 0.64, None),
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.408752, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.044504, 4.0998e-03, 3.7944e-03, -5.0547e-03, 4.2441e-03, 0.0, 0.0),
    3: (18.502, 2.8661e-02, 5.8087e-02, -1.0185e-01, 4.9818e-02, 0.0, 0.0),
    4: (-29.604, -5.9078e-02, 1.8979e-01, -2.5797e-01, 1.5802e-01, -3.4719e-02, 0.0),
    5: (-5.4222, 2.166e-02, 1.0204e-01, -9.4379e-02, 4.9368e-02, 0.0, 0.0),
    6: (-30.0, -1.201e-01, -2.5758e-02, 5.3737e-02, 2.8385e-02, -2.2037e-02, -3.0444e-05),
    7: (9.9872, -1.0811e-01, 1.1791e-02, 4.2148e-03, 3.0776e-02, -1.1369e-02, -4.6603e-04),
    8: (8.2457, 3.4187e-03, 2.4714e-02, -5.3839e-03, -4.0527e-04, 1.623e-04, 0.0),
    9: (-4.2354, -5.02e-02, 5.2215e-02, -1.14e-02, 4.6422e-04, 4.0043e-05, 0.0),
    10: (5.6545, -3.7571e-02, 7.5089e-03, 1.3211e-03, -2.706e-04, -1.1663e-05, 2.4727e-06),
    11: (-8.9122, -5.9091e-02, 1.6009e-02, -3.525e-03, 4.4081e-04, -2.4547e-05, 3.5e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8498061B2/example-1")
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
