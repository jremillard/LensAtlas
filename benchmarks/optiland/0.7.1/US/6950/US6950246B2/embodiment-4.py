"""Phone camera lens, 4 elements, 4.65 mm, f/2.8, embodiment 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.69628, -0.02078, -0.021734, 0.010103),
    5: (-1.674, 0.017428, -0.006485, 0.0),
    6: (2.2608, 0.030315, -0.0014105, 0.0),
    7: (-3.4614, -0.028465, 0.0055681, 0.0),
    8: (0.0, -0.0042958, 0.00045975, 0.0),
    9: (-6.3059, -0.013126, 0.00040147, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8, 0.91, 1.8061),  # 1
    (14.15, 0.21, None),
    (INF, 1.14, None),
    (-2.61, 0.95, 1.5091),
    (-2.1, 0.05, None),  # 5
    (-4.06, 1.58, 1.5091),
    (-0.88, 0.2, None),
    (INF, 0.5, 1.5839),
    (0.91, 0.61, None),
    (INF, 0.88, None),  # 10
    (INF, 0.02007677, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6950246B2/embodiment-4")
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


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
