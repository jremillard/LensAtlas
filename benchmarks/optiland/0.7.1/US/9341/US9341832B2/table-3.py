"""US9341832B2/table-3: microscope objective, 10 elements, 4 mm, NA 0.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 6.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    7: (0.0, 5.9524e-08, -3.8419e-10, 4.8802e-12, -6.5871e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-8.27, 1.25, 1.517),  # 1
    (9.076, 2.7, 1.717),
    (-12.651, 1.7, 1.652),
    (67.221, 16.1, None),
    (INF, 3.0, 1.517),  # 5
    (INF, 0.06, 1.557),
    (INF, 0.0, 10001.0),
    (INF, 0.06, 1.528),
    (INF, 2.5, 1.517),
    (INF, 3.0, None),  # 10
    (32.895, 5.6, 1.498),
    (-9.973, 1.2, 1.738),
    (17.9, 5.35, 1.64),
    (-30.992, 0.2, None),
    (16.869, 8.0, 1.498),  # 15
    (-12.61, 1.1, 1.517),
    (-85.133, 0.2, None),
    (12.9, 4.0, 1.603),
    (47.354, 0.2, None),
    (5.421, 4.0, 1.903),  # 20
    (4.22, 3.38, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9341832B2/table-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
out["fg1"] = value(build(ROWS[14:21], first=15).paraxial.f2())
out["fg2"] = value(build(ROWS[4:14], first=5).paraxial.f2())
out["fg3"] = value(build(ROWS[0:4]).paraxial.f2())
print(json.dumps(out))
