"""US7602560B2/example-7: miniature camera lens, 3 elements, 2.79 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.79 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.93, 0.58, (1.58913, 61.2)),  # 1: stop
    (1.456, 0.51, None),
    (11.508, 0.65, (1.58913, 61.2)),
    (3.41, 0.2, None),
    (1.344, 0.62, (1.58913, 61.2)),  # 5
    (1.449, 0.28, None),
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 0.095007, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.4835, 3.6709e-01, 7.678e-01, -4.8056e+00, 1.6643e+01, -2.164e+01, 0.0),
    2: (1.5593, 1.902e-01, 1.1263e+00, -8.3414e+00, 4.148e+01, -5.8489e+01, 0.0),
    3: (19.372, -1.2032e-01, 1.1032e-01, -5.9089e-01, 7.0145e-01, -1.7506e-01, 0.0),
    4: (-20.73, -2.9515e-01, 3.6389e-01, -4.1975e-01, 1.9781e-01, -3.2785e-02, 0.0),
    5: (-10.814, -9.4707e-02, -1.7183e-01, 1.2175e-01, -3.3532e-02, -1.9614e-02, 6.6223e-03),
    6: (-10.439, -2.2606e-02, -7.9629e-02, 2.4979e-02, -3.8435e-03, 2.2993e-03, -7.5329e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7602560B2/example-7")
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
