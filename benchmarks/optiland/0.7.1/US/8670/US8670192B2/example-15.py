"""US8670192B2/example-15: camera lens, 5 elements, 5.55 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 5.55 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-27.8765, 1.196, (1.58913, 61.1)),  # 1
    (3.4409, 1.3315, None),
    (5.3988, 3.4859, (1.788, 47.4)),
    (-7.5103, 0.1965, None),
    (INF, 1.5267, None),  # 5: stop
    (-4.3503, 0.7, (1.63355, 23.6)),
    (7.2713, 0.15, None),
    (4.9101, 2.4224, (1.51104, 56.8)),
    (-5.528, 0.2, None),
    (6.1001, 1.4002, (1.51104, 56.8)),  # 10
    (75.3572, 4.0, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.8241, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 2.7440981e-06, -9.6345305e-04, -6.4239487e-04, -5.2163716e-05, 1.0528584e-04, 7.5800068e-05, -3.2348986e-05, -2.5366681e-05),
    7: (-1.0, -1.2911222e-03, -9.5196425e-04, 4.1149386e-04, 4.2120433e-04, 7.372552e-05, -2.5307069e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.4902256e-03, 3.5535859e-03, 1.3340416e-04, 4.1279565e-05, 2.141653e-05, 1.0289107e-05, -1.8921903e-05, 3.0905318e-06),
    9: (-6.247, -4.9032362e-03, -1.8539365e-03, -1.6877995e-04, 2.4208521e-04, -7.9950162e-06, 3.6742002e-05, 0.0, 0.0),
    10: (-1.0, -2.1962282e-03, 5.3251865e-04, 9.2118751e-05, -2.7613823e-05, -2.0470402e-05, -5.5298423e-07, 0.0, 0.0),
    11: (-1.0, 4.2458089e-03, 5.9757467e-04, 1.7503558e-04, -3.8332672e-05, -6.0283584e-05, 6.9269169e-06, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8670192B2/example-15")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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


out = {"f": value(lens.paraxial.f2())}
print(json.dumps(out))
