"""US8004777B2/example-11: miniature camera lens, 4 elements, 4.92 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.92 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.05, None),  # 1: stop
    (2.16, 0.761, (1.5305, 55.7)),
    (-3.667, 0.05, None),
    (-17.871, 0.45, (1.5834, 30)),
    (2.138, 0.966, None),  # 5
    (-6.743, 1.033, (1.5305, 55.7)),
    (-1.197, 0.314, None),
    (13.472, 0.45, (1.5305, 55.7)),
    (1.227, 1.119, None),
    (INF, 0.21, (1.5168, 64.2)),  # 10
    (INF, 0.502855, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.11954, -1.11625e-03, 5.02299e-03, -2.65336e-02, 0.0, 0.0),
    3: (-3.03775, 2.13455e-03, -3.02837e-02, -4.10446e-03, 0.0, 0.0),
    4: (30.0, -2.37404e-02, 9.0068e-05, 7.6489e-03, 3.48435e-03, 0.0),
    5: (-0.697034, -2.64108e-02, 2.86265e-02, -1.37433e-03, 0.0, 0.0),
    6: (2.91724, 1.79637e-03, 1.14553e-03, -2.28329e-03, 0.0, 0.0),
    7: (-4.23647, -4.75761e-02, 1.75039e-02, -1.93795e-03, -1.10696e-04, -6.0402e-05),
    8: (-15.3274, -6.48729e-02, 1.73748e-02, -1.11303e-03, -2.29777e-04, 2.7575e-05),
    9: (-6.67032, -4.74896e-02, 9.73065e-03, -1.19692e-03, 6.5593e-05, -1.341e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8004777B2/example-11")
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
