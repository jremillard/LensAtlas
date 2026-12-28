"""US12585098B2/embodiment-3: microscope objective, 12 elements, 190 mm, NA 0.028. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 10.6399

ROWS = [  # radius, thickness, index
    (18.132, 2.19, 1.5168),  # 1
    (-400.0, 0.262, None),
    (25.904, 1.88, 1.5891),
    (-88.266, 0.965, None),
    (-54.987, 1.015, 1.834),  # 5
    (26.302, 1.049, None),
    (INF, 17.464, None),
    (-37.903, 1.166, 1.804),
    (26.687, 0.867, None),
    (37.518, 2.661, 1.6201),  # 10
    (-9.631, 0.533, None),
    (-9.04, 1.0, 1.816),
    (-20.221, 20.73, None),
    (37.898, 1.188, 1.816),
    (18.221, 12.168, None),  # 15
    (-22.542, 1.057, 1.816),
    (300.598, 3.096, None),
    (22.23, 1.444, 1.4378),
    (26.593, 1.751, None),
    (45.138, 1.017, 1.9538),  # 20
    (28.773, 1.656, None),
    (45.982, 6.409, 1.5174),
    (-22.863, 0.304, None),
    (-97.256, 2.865, 1.6201),
    (-33.202, 21.0, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12585098B2/embodiment-3")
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
