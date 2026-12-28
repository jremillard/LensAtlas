"""US5739958A/embodiment-6: microscope objective, 12 elements, 3 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius, thickness, index
    (6.0462, 2.5, 1.84666),  # 1
    (-9.3356, 0.9, 1.74),
    (4.24, 2.8617, None),
    (-3.1779, 5.5333, 1.7185),
    (6.1436, 7.3398, 1.497),  # 5
    (-5.9893, 0.2, None),
    (-28.3383, 1.1, 1.883),
    (8.8854, 3.5, 1.43875),
    (-11.9296, 1.509, None),
    (11.2549, 4.5, 1.43875),  # 10
    (-19.7586, 1.0, 1.52944),
    (25.3541, 2.5, 1.43875),
    (-91.1232, 1.7794, None),
    (10.548, 4.0, 1.43875),
    (-10.4219, 1.25, 1.6445),  # 15
    (-19.4183, 0.2, None),
    (5.3952, 2.0003, 1.883),
    (9.7625, 2.7, None),
    (INF, 3.0, 1.52289),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US5739958A/embodiment-6")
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
