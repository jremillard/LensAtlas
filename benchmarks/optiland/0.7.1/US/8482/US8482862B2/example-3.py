"""US8482862B2/example-3: microscope zoom lens, 14 elements, 63 to 1000 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # entrance pupil diameter, d5, d10, d11, d16
    1: (3.5513, 2.5379, 41.4895, 45.8266, 2.9876),
    2: (12.5147, 32.1031, 11.9243, 26.2442, 22.57),
    3: (21.1506, 41.0906, 2.9368, 2.5168, 46.2974),
}


def rows(d5, d10, d11, d16):
    """Radius, thickness, index."""
    return [
        (103.3187, 1.0, 1.83481),  # 1
        (35.8739, 3.81, 1.49782),
        (-71.1085, 0.15, None),
        (28.0389, 3.504, 1.5186),
        (46.4803, d5, None),  # 5
        (-51.7687, 1.0, 1.7725),
        (22.6357, 1.5889, None),
        (-36.4262, 1.0, 1.67),
        (12.7421, 2.5048, 1.738),
        (-102.6546, d10, None),  # 10
        (INF, d11, None),
        (54.9136, 2.4318, 1.5168),
        (-92.0011, 0.15, None),
        (47.4764, 1.0, 1.749505),
        (20.6148, 3.4738, 1.49782),  # 15
        (-74.8541, d16, None),
        (-62.841, 1.0, 1.734),
        (133.508, 0.695, None),
        (21.1808, 6.8052, 1.69895),
        (75.2274, 1.0, 1.83481),  # 20
        (19.8119, 7.0, None),
        (212.0, 3.0, 1.49782),
        (-65.1, 2.0, 1.57501),
        (-150.0, 2.0, None),
        (INF, 22.0, 1.56883),  # 25
        (INF, 183.61856, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8482862B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
