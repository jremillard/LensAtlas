"""US7420609B2/example-1: miniature camera lens, 3 elements, 3.81 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.81 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.818, 1.0, (1.5318, 56)),  # 1
    (3.713, 0.25, None),
    (INF, 0.62, None),  # 3: stop
    (-1.687, 1.22, (1.5318, 56)),
    (-0.9, 0.1, None),  # 5
    (6.8, 0.78, (1.583, 30)),
    (1.534, 1.646927, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.91572, -3.857e-03, 1.1925e-03, 1.5434e-03, -1.0585e-03, 0.0),
    2: (1.9004, 1.4293e-03, 6.6467e-02, -1.0545e-01, -2.101e-02, 0.0),
    4: (-0.19422, -2.567e-02, -2.352e-01, 3.4025e-01, -7.1481e-02, 0.0),
    5: (-2.8233, -2.1793e-01, 1.3119e-01, -8.5911e-02, 2.6341e-02, 6.505e-04),
    6: (-9.7657, -6.2544e-02, 3.0029e-02, -4.5729e-03, -2.419e-04, 5.366e-05),
    7: (-1.0932, -6.9262e-02, 1.6497e-02, -1.8007e-03, -1.619e-05, 1.1347e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7420609B2/example-1")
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
