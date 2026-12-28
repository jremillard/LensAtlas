"""US4588264A/embodiment-2: microscope objective, 12 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius, thickness, index
    (3.2816, 0.4336, 1.78934),  # 1
    (-4.4631, 0.336, 1.713),
    (1.576, 2.2086, None),
    (-1.3344, 0.3221, 1.61266),
    (5.3823, 2.676, 1.49782),  # 5
    (-2.4378, 0.0146, None),
    (11.5554, 0.2036, 1.74443),
    (4.2575, 1.6908, 1.43388),
    (-3.2435, 0.171, 1.7459),
    (-6.2046, 0.0086, None),  # 10
    (5.0967, 1.5581, 1.43388),
    (-3.9457, 0.2591, 1.7495),
    (-12.479, 0.0135, None),
    (6.9326, 0.6374, 1.49782),
    (-28.1836, 0.0144, None),  # 15
    (3.773, 0.6929, 1.49782),
    (20.3731, 0.0144, None),
    (1.9368, 0.7072, 1.52359),
    (3.5289, 1.84572, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US4588264A/embodiment-2")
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
