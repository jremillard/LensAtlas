"""US6747804B2/numerical-example-1: microscope objective, 17 elements, 1.8 mm, NA 1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.22

ROWS = [  # radius, thickness, index
    (6.8626, 3.1866, 1.72047),  # 1
    (9.1177, 4.301, 1.617),
    (3.1653, 5.6898, None),
    (-2.1276, 3.3711, 1.755),
    (134.2263, 4.2874, 1.43875),  # 5
    (-5.2275, 0.365, None),
    (-19.48, 0.9404, 1.49831),
    (11.5986, 5.407, 1.43875),
    (-9.3938, 0.2, None),
    (103.4152, 0.8, 1.755),  # 10
    (15.808, 5.8479, 1.43875),
    (-8.6458, 0.7954, 1.755),
    (-25.0008, 0.2, None),
    (41.8986, 3.0743, 1.43875),
    (-20.1093, 0.2, None),  # 15
    (10.0117, 5.6428, 1.43875),
    (61.2342, 1.2964, 1.741),
    (6.833, 5.8975, 1.43875),
    (-24.2059, 0.1205, None),
    (6.7079, 2.0521, 1.497),  # 20
    (11.5121, 0.1321, None),
    (8.396, 1.6727, 1.497),
    (11.0234, 0.2767, None),
    (2.3778, 2.7702, 1.755),
    (1.9022, 0.5136, 1.51633),  # 25
    (INF, 0.15, 1.51548),
    (INF, 0.17, 1.521),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6747804B2/numerical-example-1")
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
out["fg1"] = value(build(ROWS[6:25]).paraxial.f2())
out["fg2"] = value(build(ROWS[3:6]).paraxial.f2())
out["fg3"] = value(build(ROWS[0:3]).paraxial.f2())
print(json.dumps(out))
