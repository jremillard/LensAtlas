"""US6069744A/example-6: microscope objective, 16 elements, 1.2 mm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 1.44

ROWS = [  # radius, thickness, index
    (-13.6533, 0.5, 1.788),  # 1
    (5.8863, 2.0, 1.78472),
    (-2.8474, 0.5, 1.6445),
    (9.3403, 5.3531, None),
    (-2.1023, 2.1176, 1.874),  # 5
    (-6.0, 7.5471, 1.76182),
    (-6.7305, 1.7922, None),
    (-95.8225, 0.9946, 1.7185),
    (8.4854, 1.5023, None),
    (-319.9092, 5.4, 1.43875),  # 10
    (-5.9215, 1.5, 1.6134),
    (-16.1692, 0.2, None),
    (313.8411, 6.0, 1.43875),
    (-10.9328, 0.2, None),
    (-39.4909, 1.5, 1.6134),  # 15
    (14.6507, 6.5, 1.43875),
    (-29.5832, 0.2, None),
    (20.5622, 7.1, 1.43875),
    (-19.3544, 2.2, 1.6134),
    (23.439, 7.2, 1.43875),  # 20
    (-21.7292, 0.2, None),
    (27.9035, 2.7, 1.834),
    (52.0182, 0.2, None),
    (12.9167, 3.3, 1.834),
    (27.2302, 11.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US6069744A/example-6")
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
