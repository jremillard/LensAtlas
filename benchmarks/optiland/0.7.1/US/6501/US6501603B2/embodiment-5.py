"""US6501603B2/embodiment-5: microscope objective, 18 elements, 3.001 mm, NA 1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 8.4028

ROWS = [  # radius, thickness, index
    (11.0608, 8.7151, 1.74),  # 1
    (-19.6332, 2.6782, 1.58313),
    (4.2338, 1.7, None),
    (-4.6453, 0.6326, 1.6445),
    (5.7731, 7.5241, 1.497),  # 5
    (-9.4998, 0.1, None),
    (10.7338, 3.0, 1.497),
    (-19.1157, 0.1, None),
    (93.3387, 2.9575, 1.56907),
    (-9.6911, 1.1499, 1.52944),  # 10
    (6.4476, 1.9, None),
    (-9.8227, 3.9438, 1.52944),
    (50.0, 2.3557, 1.497),
    (-14.2362, 0.14, None),
    (42.6139, 5.6861, 1.497),  # 15
    (-5.8324, 1.602, 1.6445),
    (-45.6989, 0.2, None),
    (15.3973, 6.0818, 1.43875),
    (-12.1793, 1.4172, 1.6134),
    (13.3867, 6.0, 1.497),  # 20
    (-13.4453, 0.1, None),
    (20.9203, 1.7656, 1.497),
    (-418.2838, 0.14, None),
    (15.1425, 2.7835, 1.56907),
    (46.8838, 0.14, None),  # 25
    (4.2351, 5.6845, 1.883),
    (1.8293, 0.25, 1.51633),
    (INF, 0.138, 1.515),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6501603B2/embodiment-5")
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


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
