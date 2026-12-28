"""US7995293B2/example-6: camera lens, 4 elements, 2.64 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 2
EPD = 2.64 / 2.88

ROWS = [  # radius, thickness, (index, Abbe number)
    (0.915, 0.35, (1.514, 56.5)),  # 1
    (INF, 0.3, (1.52, 62)),  # 2: stop
    (INF, 0.17, (1.514, 56.5)),
    (3.087, 0.31, None),
    (-6.096, 0.2, (1.571, 34.9)),  # 5
    (INF, 1.1, (1.52, 62)),
    (INF, 0.3, (1.571, 34.9)),
    (5.576, 0.09, None),
    (INF, 0.5, (1.507, 63.4)),
    (INF, -0.03093, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.6456, -1.522e-01, 4.2703e+00, -3.4077e+01, 1.5134e+02, -3.4871e+02, 3.2787e+02),
    4: (-5.919, 3.9272e-01, -5.4657e+00, 4.6511e+01, -1.4653e+02, 1.926e+01, 5.1393e+02),
    5: (28.141, -6.9873e-01, 4.7225e+00, -4.0103e+01, 1.76433e+02, -4.1065e+02, 3.7195e+02),
    8: (-30.0, -4.1539e-03, -3.4432e-03, -4.9522e-02, 2.6827e-02, -4.4354e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7995293B2/example-6")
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
print(json.dumps(out))
