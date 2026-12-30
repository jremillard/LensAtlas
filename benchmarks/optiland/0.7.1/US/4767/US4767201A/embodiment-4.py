"""Camera lens, 4 elements, 100 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    4: (0.0, -0.00248961, 0.0, 1.76988e-06, 5.84745e-08, 2.19216e-10, -5.40366e-12, -1.34142e-13, -1.9922e-15, -2.43082e-17),
    8: (0.0, 0.00201914, 0.0, -3.57968e-06, 7.32965e-07, -3.33395e-08, -2.11258e-10, 7.11969e-12, 9.2902e-13, 1.77127e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (23.314, 9.33, 1.6228),  # 1
    (66.942, 3.33, None),
    (-115.005, 2.67, 1.84666),
    (36.535, 3.0, None),
    (56.237, 5.67, 1.5927),  # 5
    (-49.885, 18.62, None),
    (-15.016, 3.33, 1.6968),
    (-19.209, 46.7, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4767201A/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^1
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
