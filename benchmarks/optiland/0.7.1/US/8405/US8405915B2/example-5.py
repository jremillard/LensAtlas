"""US8405915B2/example-5: camera lens, 21 elements, 81.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27
EPD = 81.6 / 4.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (179.4338, 2.5, (1.8061, 40.9)),  # 1
    (89.5051, 10.0, (1.49782, 82.5)),
    (-446.64, 0.1, None),
    (110.9379, 5.5, (1.49782, 82.5)),
    (234.3333, 14.531, None),  # 5
    (92.309, 3.3, (1.78472, 25.7)),
    (70.7791, 8.4, (1.48749, 70.5)),
    (-25475.849, 2.0014, None),
    (1009.0937, 4.8, (1.80518, 25.4)),
    (-89.8865, 1.8, (1.7725, 49.6)),  # 10
    (65.0749, 4.0, None),
    (-181.3777, 1.7, (1.7725, 49.6)),
    (36.8152, 6.0, (1.78472, 25.7)),
    (226.5434, 4.2, None),
    (-66.7353, 2.0, (1.62299, 58.2)),  # 15
    (368.8553, 54.2333, None),
    (66.6763, 5.0, (1.56384, 60.7)),
    (-110.2881, 0.1, None),
    (44.79, 6.2, (1.48749, 70.5)),
    (-80.0154, 2.0, (1.7552, 27.5)),  # 20
    (132.4317, 0.1, None),
    (115.9136, 5.0, (1.48749, 70.5)),
    (-100.6044, 2.8656, None),
    (-47.5857, 4.0, (1.80809, 22.8)),
    (-36.6835, 1.8, (1.72916, 54.7)),  # 25
    (173.4251, 2.3, None),
    (INF, 10.0853, None),  # 27: stop
    (470.5912, 4.0, (1.48749, 70.5)),
    (-41.7072, 0.1, None),
    (51.3411, 1.2, (1.801, 35)),  # 30
    (34.1887, 5.0, (1.48749, 70.5)),
    (-432.2669, 20.4765, None),
    (-31.9511, 1.1, (1.788, 47.4)),
    (32.823, 4.5, (1.6727, 32.1)),
    (-81.3002, 55.724328, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405915B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
