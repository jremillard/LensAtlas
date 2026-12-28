"""US9366850B2/example-4: microscope objective, 15 elements, 2 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    12: (-1.0, 4.11668e-08, 8.52212e-11, 7.60013e-14, 3.05264e-17, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.719, 0.7, 1.6935),  # 1
    (3.092, 1.8, 1.84666),
    (-11.276, 1.0, 1.788),
    (10.08, 1.0, None),
    (INF, 4.2, None),  # 5
    (-6.95, 1.0, 1.6727),
    (20.594, 3.5, 1.43425),
    (-4.811, 1.3, 1.6935),
    (-8.41, 0.2, None),
    (INF, 3.0, 1.5168),  # 10
    (INF, 0.06, 1.5569),
    (INF, 0.0, 10001.0),
    (INF, 0.06, 1.5276),
    (INF, 2.5, 1.5168),
    (INF, 1.2, None),  # 15
    (-38.548, 1.0, 1.72342),
    (38.548, 3.9, 1.49782),
    (-15.833, 0.2, None),
    (80.931, 4.7, 1.49782),
    (-13.735, 1.2, 1.6134),  # 20
    (33.847, 4.6, 1.49782),
    (-29.51, 0.1, None),
    (39.808, 1.2, 1.6134),
    (19.17, 5.9, 1.49782),
    (-45.256, 0.1, None),  # 25
    (20.743, 4.0, 1.56907),
    (INF, 0.1, None),
    (11.6, 3.2, 1.72916),
    (17.818, 12.18, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9366850B2/example-4")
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
print(json.dumps(out))
