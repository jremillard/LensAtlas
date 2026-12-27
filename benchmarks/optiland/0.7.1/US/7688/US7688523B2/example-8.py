"""US7688523B2/example-8: miniature camera lens, 4 elements, 5.842 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.842 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.0, None),  # 1: stop
    (3.781, 1.4, (1.5305, 55.7)),
    (-2.958, 0.3, None),
    (-5.603, 0.44, (1.632, 23.4)),
    (3.902, 0.75, None),  # 5
    (2.978, 0.72, (1.632, 23.4)),
    (4.997, 0.98, None),
    (2.369, 0.8, (1.5305, 55.7)),
    (1.832, 0.8, None),
    (INF, 0.1, (1.5163, 64.1)),  # 10
    (INF, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.53288, -1.8069e-02, -4.9616e-03, -1.7656e-03, 0.0, 0.0),
    3: (-5.3138, -3.4073e-02, 8.5916e-03, -2.966e-03, 0.0, 0.0),
    4: (10.081, -6.815e-03, 4.2222e-02, -1.3918e-02, 2.1307e-03, 0.0),
    5: (1.5342, -4.1071e-02, 4.064e-02, -1.5348e-02, 4.1368e-03, -5.4236e-04),
    6: (-4.5664, -6.0623e-03, 2.3874e-03, -7.4945e-04, 1.1809e-04, -4.843e-06),
    7: (-29.079, -2.2034e-03, 1.0584e-03, -4.2759e-04, 6.6074e-05, -3.9e-07),
    8: (-5.4077, -5.2344e-02, 4.949e-04, 4.5722e-04, 1.7745e-05, -2.718e-06),
    9: (-3.8618, -3.7068e-02, 3.5887e-03, -3.1961e-04, 2.7088e-05, -1.157e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7688523B2/example-8")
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
