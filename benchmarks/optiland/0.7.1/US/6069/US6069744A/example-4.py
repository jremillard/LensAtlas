"""US6069744A/example-4: microscope objective, 20 elements, 1.2 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.68

ROWS = [  # radius, thickness, index
    (-9.962, 0.386, 1.56384),  # 1
    (4.2878, 0.9055, 1.7552),
    (-5.0498, 0.4364, None),
    (-4.8217, 0.7465, 1.883),
    (3.3995, 2.0053, None),  # 5
    (-7.8718, 1.5266, 1.74),
    (-3.0804, 1.1003, 1.6779),
    (5.9121, 1.6779, 1.80518),
    (-9.6049, 1.1847, None),
    (-17.5755, 1.4415, 1.6445),  # 10
    (10.3325, 1.3405, None),
    (-7.9395, 0.9458, 1.7185),
    (20.4563, 3.2331, 1.43875),
    (-8.406, 0.0929, None),
    (15.4379, 6.0777, 1.43875),  # 15
    (-7.8203, 1.976, 1.6134),
    (-12.5961, 0.302, None),
    (71.749, 1.2471, 1.6134),
    (10.7326, 11.0211, 1.43875),
    (-10.7165, 1.7213, 1.6134),  # 20
    (-40.1665, 0.2893, None),
    (41.5623, 7.0271, 1.43875),
    (-12.4221, 2.03, 1.6134),
    (21.9151, 7.0161, 1.56907),
    (-32.3803, 0.2726, None),  # 25
    (42.9409, 4.1923, 1.56907),
    (-51.8287, 0.2416, None),
    (18.6951, 3.6884, 1.56907),
    (100.2156, 0.1333, None),
    (10.8342, 2.7769, 1.883),  # 30
    (15.5119, 9.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6069744A/example-4")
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
