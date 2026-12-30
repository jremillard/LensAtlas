"""Single plastic lens with parallel light inside, NA 0.47, terms up to the 40th power. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.78  # um
STOP = 1
EPD = 0.14  # no value depends on it
DISTANCE = 13.447  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30, A32, A34, A36, A38, A40
    1: (-1.0, -0.0005363691345, 7.449719096e-06, -1.016339018e-07, -1.966773871e-07, 9.415059739e-07, -3.062418961e-06, 7.117879934e-06, -1.21417399e-05, 1.548568761e-05, -1.494984713e-05, 1.0999672e-05, -6.179572934e-06, 2.640773469e-06, -8.496807584e-07, 2.019350121e-07, -3.430083471e-08, 3.931383922e-09, -2.719506445e-10, 8.563070683e-12),
    2: (-1.0, 0.05125784921, -0.01466651437, 0.005212967886, -0.00206884828, 0.0008779736656, -0.0003892564622, 0.0001770693412, -8.084716897e-05, 3.591683212e-05, -1.493001801e-05, 5.571960943e-06, -1.796544263e-06, 4.835163117e-07, -1.051493589e-07, 1.784146723e-08, -2.259924123e-09, 2.001102091e-10, -1.101287862e-11, 2.828159074e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.519161, 3.0, 1.4848),  # 1
    (-1.417649, 2.924, None),  # 2
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5013143A/fig-9")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
