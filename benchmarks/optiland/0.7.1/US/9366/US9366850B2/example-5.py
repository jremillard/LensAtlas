"""US9366850B2/example-5: microscope objective, 15 elements, 2 mm, NA 0.6. Optiland 0.7.1.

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
    12: (-1.0, 6.66667e-08, -8.55266e-12, 7.1325e-14, -8.32008e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-4.255, 0.7, 1.6935),  # 1
    (2.816, 1.8, 1.84666),
    (-8.297, 1.0, 1.8044),
    (8.906, 1.0, None),
    (INF, 4.2, None),  # 5
    (-6.922, 1.0, 1.64769),
    (19.133, 3.5, 1.43425),
    (-4.721, 1.3, 1.6935),
    (-7.371, 0.2, None),
    (INF, 3.0, 1.5168),  # 10
    (INF, 0.06, 1.5569),
    (INF, 0.0, 10001.0),
    (INF, 0.06, 1.5276),
    (INF, 2.5, 1.5168),
    (INF, 1.2, None),  # 15
    (-35.407, 1.0, 1.72342),
    (45.081, 3.8, 1.49782),
    (-18.233, 0.2, None),
    (618.196, 1.2, 1.72342),
    (18.566, 5.3, 1.603),  # 20
    (-38.948, 0.1, None),
    (35.04, 5.0, 1.49782),
    (-26.659, 1.2, 1.6134),
    (46.563, 5.0, 1.49782),
    (-30.812, 0.1, None),  # 25
    (22.632, 3.8, 1.5924),
    (500.0, 0.1, None),
    (11.479, 3.2, 1.72916),
    (19.0, 12.18, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF, first=1):  # first: number in the lens
    lens = Optic("US9366850B2/example-5")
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
out["fg1"] = value(build(ROWS[9:29], first=10).paraxial.f2())
out["fg2"] = value(build(ROWS[0:9]).paraxial.f2())
print(json.dumps(out))
