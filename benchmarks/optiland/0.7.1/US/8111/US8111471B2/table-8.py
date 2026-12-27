"""US8111471B2/table-8: miniature camera lens, 4 elements, 2.46 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.946, 0.201, (1.514, 58.1)),  # 1: stop
    (INF, 0.3, (1.6492, 29.9)),
    (INF, 0.05, (1.514, 58.1)),
    (2.286, 0.459, None),
    (-2.341, 0.89, (1.5264, 53.8)),  # 5
    (-0.995, 0.2, None),
    (1.718, 0.4, (1.632, 23.4)),
    (0.696, 0.315, None),
    (INF, 0.2, (1.5163, 64.1)),
    (INF, 0.199962, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.93086, 0.0, -3.272e-01, 6.6567e-01, -1.4742e+00, 0.0, 0.0),
    4: (9.0114, 1.4931e-01, 3.9723e-01, -9.4261e-01, 6.4118e+00, 0.0, 0.0),
    5: (-8.0161, -2.6422e-01, -9.1341e-01, -3.7717e-01, 1.0403e+01, -3.2261e+01, 3.8107e+01),
    6: (-0.38908, -3.6779e-01, 7.4698e-01, -8.83e-01, 2.6488e-02, 6.9897e-01, -2.2672e-01),
    7: (-30.0, -8.4056e-01, 5.5177e-01, -1.7421e-02, -8.2653e-02, 1.7336e-02, 0.0),
    8: (-5.4862, -2.97e-01, 1.7929e-01, -8.5911e-02, 2.6154e-02, -3.4755e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8111471B2/table-8")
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
