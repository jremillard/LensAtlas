"""Camera lens, 4 elements, 2.358 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2  # not given in the patent
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.225175, -0.319327, -0.915425, -0.600012),
    4: (-0.062686, 0.0609215, -0.0755352, 0.0290687, 0.190899),
    5: (-0.872817, -0.169716, 1.99671, -1.23634, 0.12567),
    6: (-0.855823, -0.0279271, 0.340077, 0.196164, -0.187546),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.16, None),  # 1
    (INF, 0.16, None),
    (11.81, 1.04, 1.525),
    (-0.876, 0.637961, None),
    (-0.423, 0.45, 1.607),  # 5
    (-0.616, 0.270362, None),
    (INF, 0.55, 1.517),
    (INF, 0.4, None),
    (INF, 0.4, 1.517),
    (INF, 0.184347, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7027234B2/embodiment-6")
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
out["bf"] = focus(lens)
print(json.dumps(out))
