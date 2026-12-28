"""US4487485A/example-1: camera lens, 9 elements, 100 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 100 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (391.289, 7.04, (1.58913, 61)),  # 1
    (5866.233, 0.22, None),
    (71.556, 3.33, (1.48749, 70.1)),
    (38.809, 17.11, None),
    (144.444, 2.89, (1.48749, 70.1)),  # 5
    (47.511, 23.13, None),
    (126.869, 34.47, (1.72, 43.7)),
    (-30309.433, 3.889, None),
    (INF, 3.891, None),  # 9: stop
    (270, 23.67, (1.72, 43.7)),  # 10
    (-91.867, 4.33, None),
    (-174.198, 11.89, (1.80518, 25.4)),
    (118.222, 6.18, None),
    (-169.133, 5.56, (1.83481, 42.7)),
    (-82, 0.22, None),  # 15
    (-2966.666, 2.67, (1.80518, 25.4)),
    (208, 9.04, (1.804, 46.6)),
    (-152.087, 137.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US4487485A/example-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
