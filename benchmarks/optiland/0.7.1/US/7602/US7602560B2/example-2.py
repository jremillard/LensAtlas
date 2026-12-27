"""US7602560B2/example-2: miniature camera lens, 3 elements, 2.82 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.912, 0.57, (1.58913, 61.2)),  # 1: stop
    (1.342, 0.4, None),
    (4.796, 0.5, (1.58913, 61.2)),
    (2.251, 0.25, None),
    (1.548, 0.76, (1.58913, 61.2)),  # 5
    (2.087, 0.28, None),
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 0.180249, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.1712, 3.5319e-01, 5.9309e-01, -3.8765e+00, 1.6028e+01, -2.3602e+01),
    2: (1.9031, 1.3795e-01, 1.0257e+00, -8.2172e+00, 4.5139e+01, -6.8786e+01),
    3: (-13.064, -2.1402e-01, 4.2196e-01, -1.1051e+00, 1.2848e+00, -4.0354e-01),
    4: (-30.0, -1.8132e-01, 3.349e-01, -3.9312e-01, 2.3427e-01, -5.7451e-02),
    5: (-9.9406, -1.8351e-01, 5.8356e-02, 2.6167e-02, -2.459e-02, 4.8367e-03),
    6: (-11.267, -9.5574e-02, -7.6973e-03, 6.7328e-03, -2.6532e-04, -3.4709e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7602560B2/example-2")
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
