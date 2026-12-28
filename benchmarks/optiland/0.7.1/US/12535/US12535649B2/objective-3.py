"""US12535649B2/objective-3: microscope objective, 13 elements, 3.6 mm, NA 0.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.904

ROWS = [  # radius, thickness, index
    (21.1397, 1.552, 1.8),  # 1
    (-8.9801, 2.814, 1.48749),
    (4.7575, 2.522, None),
    (-3.0206, 2.57, 1.65412),
    (-9.8501, 4.768, 1.56907),  # 5
    (-6.337, 0.2, None),
    (117.9018, 4.954, 1.43875),
    (-6.4238, 0.5, 1.6134),
    (10.6324, 4.205, 1.43875),
    (-18.8709, 0.25, None),  # 10
    (12.6408, 6.14, 1.43875),
    (-15.002, 1.56, 1.65412),
    (-52.3455, 0.2, None),
    (17.7012, 2.525, 1.6134),
    (7.8819, 6.006, 1.43875),  # 15
    (-38.6247, 0.15, None),
    (8.7229, 2.143, 1.56907),
    (23.7453, 0.2, None),
    (5.5117, 2.306, 1.883),
    (8.2556, 3.733, None),  # 20
    (INF, 0.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12535649B2/objective-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["fg1"] = value(build(ROWS[10:20]).paraxial.f2())
out["fg2"] = value(build(ROWS[0:10]).paraxial.f2())
print(json.dumps(out))
