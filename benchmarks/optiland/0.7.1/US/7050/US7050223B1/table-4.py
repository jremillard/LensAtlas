"""US7050223B1/table-4: microscope objective, 16 elements, 1.33 mm, NA 0.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given here
EPD = 2.3984

ROWS = [  # radius, thickness, index
    (17.902, 1.7, 1.508551),  # 1
    (-2.557, 1.01, 1.468033),
    (3.58, 7.8, None),
    (-57.986, 1.0, 1.508551),
    (5.786, 2.32, 1.468033),  # 5
    (-3.579, 1.0, 1.508551),
    (5.502, 2.975, None),
    (19.519, 4.4, 1.468033),
    (-8.415, 0.1, None),
    (-124.013, 1.5, 1.508551),  # 10
    (8.159, 4.72, 1.468033),
    (-6.734, 1.5, 1.508551),
    (-27.187, 0.2, None),
    (13.463, 3.91, 1.468033),
    (-8.303, 1.5, 1.508551),  # 15
    (6.084, 4.31, 1.468033),
    (-16.011, 0.4, None),
    (6.669, 4.16, 1.468033),
    (-6.883, 1.2, 1.508551),
    (6.503, 0.1, None),  # 20
    (3.003, 2.1, 1.468033),
    (17.643, 0.1, None),
    (1.302, 1.22, 1.508551),
    (1.302, 0.3616, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7050223B1/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
