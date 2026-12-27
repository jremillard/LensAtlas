"""US8111471B2/table-5: miniature camera lens, 5 elements, 2.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.75 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.863, 0.248, (1.514, 58.1)),  # 1: stop
    (INF, 0.3, (1.6492, 29.9)),
    (INF, 0.05, (1.514, 58.1)),
    (1.834, 0.487, None),
    (-1.335, 0.469, (1.5264, 53.8)),  # 5
    (-1.294, 0.419, None),
    (1.846, 0.067, (1.54, 33)),
    (INF, 0.3, (1.474, 56.4)),
    (INF, 0.148, (1.514, 58.1)),
    (0.982, 0.265, None),  # 10
    (INF, 0.3, (1.5163, 64.1)),
    (INF, 0.154509, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.58311, -5.4768e-02, -1.4172e-01, 1.4447e-01, -1.037e+00, 0.0, 0.0),
    4: (9.2173, 7.923e-02, 2.1572e-01, -1.1343e+00, 7.8484e+00, 0.0, 0.0),
    5: (0.85946, -5.1625e-01, -3.9987e-01, -3.0533e-01, 4.1271e+00, -3.7229e+01, 9.3731e+01),
    6: (1.2394, -4.8765e-01, 8.0583e-01, -9.5975e-01, 2.5339e-01, 1.1278e+00, 5.8523e-01),
    7: (-17.906, -5.5729e-01, 3.5754e-01, -1.0052e-02, -5.5453e-02, 1.3631e-02, 0.0),
    10: (-6.2139, -1.947e-01, 8.9227e-02, -4.9374e-02, 1.8147e-02, -2.627e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8111471B2/table-5")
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
