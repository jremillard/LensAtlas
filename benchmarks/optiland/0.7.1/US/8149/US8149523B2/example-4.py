"""US8149523B2/example-4: miniature camera lens, 4 elements, 4.15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.15 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (1.937, 0.771, (1.5891, 61.2)),
    (38.199, 0.05, None),
    (3.749, 0.35, (1.632, 23.4)),
    (1.843, 0.634, None),  # 5
    (-8.362, 0.736, (1.5305, 55.7)),
    (-2.261, 0.819, None),
    (1.831, 0.462, (1.5305, 55.7)),
    (0.965, 0.55, None),
    (INF, 0.145, (1.5163, 64.1)),  # 10
    (INF, 0.329306, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.038718, 1.4489e-03, 2.9053e-04, 1.1852e-03, 0.0, 0.0),
    3: (-30.0, -4.6153e-03, 6.4417e-02, -2.9302e-02, 0.0, 0.0),
    4: (-9.4872, -1.7413e-02, 4.444e-02, 2.5044e-02, -3.0185e-02, 0.0),
    5: (-1.3412, -2.6524e-04, 2.009e-02, -6.7957e-03, 3.9536e-02, -2.5034e-02),
    6: (18.5, -7.907e-03, 2.27e-02, -1.3006e-02, 3.0632e-03, 5.0448e-05),
    7: (0.16179, -1.1007e-02, 2.8214e-02, -5.455e-03, 4.1053e-03, -1.1456e-03),
    8: (-30.0, -1.4995e-01, 4.739e-02, -6.2134e-03, 3.8209e-04, -1.0089e-05),
    9: (-7.8018, -6.3772e-02, 1.2885e-02, -2.3962e-03, 3.0047e-04, -1.5595e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8149523B2/example-4")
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
