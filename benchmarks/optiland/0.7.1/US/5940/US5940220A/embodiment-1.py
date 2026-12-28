"""US5940220A/embodiment-1: microscope objective, 13 elements, 3.33 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d11, d15
    1: (4.662, 0.7, 22.0),
    2: (4.662, 2.7, 20.0),
    3: (4.662, 5.3, 17.4),
}


def rows(d11, d15):
    """Radius, thickness, index."""
    return [
        (-10.618, 1.0, 1.5186),  # 1
        (7.989, 1.8, 1.6727),
        (-32.962, 1.0, 1.58913),
        (22.637, d15, None),
        (30.112, 3.5, 1.43388),  # 5
        (-9.87, 1.2, 1.713),
        (14.212, 3.2, 1.56384),
        (-25.445, d11, None),
        (38.111, 3.7, 1.43388),
        (-14.602, 1.2, 1.60342),  # 10
        (26.068, 3.3, 1.49782),
        (-32.474, 0.2, None),
        (18.834, 1.3, 1.52682),
        (10.136, 5.0, 1.49782),
        (-63.019, 0.2, None),  # 15
        (11.54, 2.9, 1.49782),
        (38.885, 0.2, None),
        (7.107, 6.0, 1.713),
        (7.604, 3.087, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5940220A/embodiment-1")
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
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
