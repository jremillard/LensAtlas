"""US8004777B2/example-14: miniature camera lens, 4 elements, 4.22 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.22 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.721, 0.716, (1.5305, 55.7)),
    (112.701, 0.05, None),
    (4.093, 0.35, (1.632, 23.4)),
    (1.784, 0.635, None),  # 5
    (-6.829, 0.68, (1.5305, 55.7)),
    (-2.113, 0.912, None),
    (1.966, 0.45, (1.5305, 55.7)),
    (1.029, 0.55, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.358382, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.557287, -3.87529e-03, 2.76089e-03, 9.80518e-03, -6.68125e-03, 0.0),
    3: (-29.9419, 5.99754e-02, 5.19168e-02, -2.02221e-02, 2.52517e-02, 0.0),
    4: (-3.34278, -1.11534e-02, 3.63835e-02, 1.10419e-02, -9.23944e-03, 0.0),
    5: (-1.76835, -1.87127e-03, 8.51496e-03, 2.47023e-02, -5.83535e-03, 0.0),
    6: (23.4611, 5.74265e-03, 6.78494e-03, 1.3395e-02, -1.26263e-02, 3.82786e-03),
    7: (0.116809, 2.10331e-03, 1.44314e-02, 5.71873e-03, 1.12536e-03, -1.03548e-03),
    8: (-23.5706, -1.46672e-01, 4.75667e-02, -6.43218e-03, 3.99116e-04, -9.0111e-06),
    9: (-6.83341, -6.85342e-02, 1.66888e-02, -3.19195e-03, 3.80593e-04, -1.85925e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-14")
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
