"""US3741630A/embodiment-1: camera lens, 10 elements, 1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 1 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.8788, 0.3404, (1.5891, 61)),  # 1
    (2.5106, 2.383, None),
    (8.4135, 0.5167, (1.7847, 25.6)),
    (18.4891, 0.2432, (1.5891, 61)),
    (2.155, 1.7556, None),  # 5
    (-37.9278, 0.1945, (1.67, 57.3)),
    (2.155, 0.5957, (1.6668, 33)),
    (12.2238, 1.0057, None),
    (18.9741, 0.2432, (1.7865, 50.1)),
    (1.3584, 0.8377, (1.6032, 42.3)),  # 10
    (-5.6012, 1.521, None),
    (INF, 0.0, None),  # 12: stop
    (-7.7271, 0.5678, (1.5173, 69.3)),
    (-3.1809, 0.0243, None),
    (3.3374, 0.1824, (1.9229, 20.9)),  # 15
    (2.0547, 0.6237, (1.5173, 69.3)),
    (-3.6401, 4.5855, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US3741630A/embodiment-1")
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
