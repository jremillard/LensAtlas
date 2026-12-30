"""Phone camera lens with a liquid lens for focusing, set to 50 cm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it
DISTANCE = 500.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.045245, 0.00774796, 0.0084495, -0.0129965, 0.00814267, -0.00142054),
    6: (0.0, -0.0182173, 0.0119808, -0.0267056, 0.0254854, -0.00582323),
    7: (-0.848127, 0.0306269, 0.0080119, 0.0648158, -0.0295118, 0.00369651),
    8: (-2.483518, -0.109113, 0.0538957, 0.0130828, -0.00680272, 0.000575392),
    9: (-4.81634, -0.0209989, 0.013653, -0.00436719, 0.000659467, -3.97278e-05),
    10: (-11.908208, -0.033809, 0.0133252, -0.00278504, 0.000279674, -1.1641e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1, None),  # 1
    (2.73318, 0.85, 1.53),
    (INF, 0.357, 1.35),
    (-27.959, 0.143, 1.45),
    (INF, 0.55, 1.53),  # 5
    (-21.51935, 0.74807, None),
    (-0.96679, 0.65, 1.608),
    (-1.04457, 0.1, None),
    (4.05002, 1.320015, 1.53),
    (2.24942, 0.82298, None),  # 10
    (INF, 0.55, 1.517),
    (INF, 0.677388, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7142368B2/50-cm")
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
out["image"] = focus(lens)
print(json.dumps(out))
