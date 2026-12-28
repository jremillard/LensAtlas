"""US11086116B2/objective-3: microscope objective, 15 elements, 4.5 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given in the patent
EPD = 12.6

ROWS = [  # radius, thickness, index
    (9.5466, 2.0, 1.8629),  # 1
    (14.6738, 1.5268, None),
    (9.122, 3.1904, 1.53947),
    (42.8204, 1.0802, 1.82017),
    (4.8061, 4.5371, None),  # 5
    (-4.783, 2.1485, 1.61669),
    (135.9473, 4.5347, 1.59732),
    (-7.8039, 0.2365, None),
    (387.156, 6.0862, 1.43986),
    (-7.7734, 0.55, 1.64132),  # 10
    (48.8922, 3.1086, 1.57098),
    (-19.2828, 0.2, None),
    (19.3251, 6.185, 1.57098),
    (-15.4508, 0.55, 1.64132),
    (14.1539, 6.4782, 1.43986),  # 15
    (-16.6134, 0.125, None),
    (9.268, 3.0976, 1.57098),
    (16.567, 0.125, None),
    (5.1937, 3.3311, 1.82017),
    (6.1045, 0.2119, None),  # 20
    (4.2803, 2.7768, 2.15859),
    (1.4658, 0.45, 1.52458),
    (INF, 0.1829, 1.51793),
    (INF, 0.17, 1.52626),
    (INF, 0.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US11086116B2/objective-3")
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
print(json.dumps(out))
