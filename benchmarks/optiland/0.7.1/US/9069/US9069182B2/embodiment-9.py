"""US9069182B2/embodiment-9: microscope tube lens, 6 elements, 180 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 22.4998

ROWS = [  # radius, thickness, index
    (INF, 162.0, None),  # 1
    (51.881, 10.4, 1.497),
    (-187.924, 1.0, None),
    (41.824, 9.3, 1.497),
    (291.175, 10.0, 1.788),  # 5
    (33.509, 16.745, None),
    (-30.061, 9.5, 1.53172),
    (-64.037, 47.629, None),
    (60.347, 8.0, 1.8061),
    (144.524, 4.082, None),  # 10
    (-94.659, 5.5, 1.62004),
    (-226.77, 42.844, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US9069182B2/embodiment-9")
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
