"""US9341832B2/example-3: microscope objective, 12 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 2.394

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    8: (0.0, 7.3529e-08, -1.2704e-09, 3.6213e-11, -1.4394e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.986, 2.2, 1.785),  # 1
    (-6.681, 1.0, 1.734),
    (4.178, 3.0, None),
    (-6.151, 1.7, 1.517),
    (6.151, 12.0, None),  # 5
    (INF, 3.0, 1.517),
    (INF, 0.06, 1.557),
    (INF, 0.0, 10001.0),
    (INF, 0.06, 1.528),
    (INF, 2.5, 1.517),  # 10
    (INF, 0.7, None),
    (89.173, 1.0, 1.804),
    (10.13, 4.7, 1.498),
    (-21.57, 0.15, None),
    (14.331, 6.7, 1.498),  # 15
    (-12.192, 1.0, 1.673),
    (13.3, 5.6, 1.498),
    (-30.758, 0.2, None),
    (19.297, 1.3, 1.569),
    (12.264, 6.2, 1.498),  # 20
    (-27.978, 0.15, None),
    (9.566, 2.9, 1.603),
    (18.2, 0.15, None),
    (5.03, 3.5, 1.804),
    (5.29, 2.95, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9341832B2/example-3")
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
out["fg1"] = value(build(ROWS[18:25], first=19).paraxial.f2())
out["fg2"] = value(build(ROWS[5:18], first=6).paraxial.f2())
out["fg3"] = value(build(ROWS[0:5]).paraxial.f2())
print(json.dumps(out))
