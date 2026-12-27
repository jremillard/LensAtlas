"""US7602560B2/example-6: miniature camera lens, 3 elements, 2.81 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.81 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.877, 0.63, (1.58913, 61.2)),  # 1: stop
    (1.53, 0.28, None),
    (-8.589, 0.51, (1.80518, 25.4)),
    (4.626, 0.22, None),
    (1.639, 0.82, (1.58913, 61.2)),  # 5
    (2.894, 0.3, None),
    (INF, 0.4, (1.51633, 64.1)),
    (INF, 0.186642, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5561, 2.9416e-01, 4.7112e-01, -1.579001e+00, 4.4991e+00, -2.8412e+00, 0.0),
    2: (6.1732, 8.162e-03, -6.5049e-01, 7.4033e+00, -3.7349e+01, 7.1823e+01, 0.0),
    3: (30.0, -2.7495e-01, -6.1904e-01, 4.2608e+00, -1.4797e+01, 9.3651e+00, 0.0),
    4: (9.3248, -5.0168e-01, 8.8234e-01, -9.9633e-01, 5.6888e-01, -1.1801e-01, 0.0),
    5: (-12.286, -2.5588e-01, 1.3482e-01, 1.3386e-02, -3.0946e-02, 9.3373e-03, -8.0268e-04),
    6: (-9.6224, -1.2914e-01, 5.7618e-03, 9.8605e-03, -7.0953e-03, 2.0401e-03, -1.2554e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7602560B2/example-6")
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
