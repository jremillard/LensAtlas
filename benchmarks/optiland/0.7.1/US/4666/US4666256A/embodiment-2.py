"""US4666256A/embodiment-2: microscope objective, 12 elements, 1 mm, NA 0.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d7, d11
    1: (1.4, 0.3978, 1.2143),
    2: (1.4, 0.9487, 0.66342),
    3: (1.4, 1.3036, 0.3085),
}


def rows(d7, d11):
    """Radius, thickness, index."""
    return [
        (1.6587, 0.8583, 1.6165),  # 1
        (-1.1462, 0.2552, 1.61266),
        (0.8604, 1.5774, None),
        (-1.8223, 0.6263, 1.49782),
        (-1.32, 0.1508, 1.74),  # 5
        (-6.2412, 0.5915, 1.49782),
        (-1.4498, d11, None),
        (9.2691, 0.232, 1.6968),
        (1.9434, 1.2062, 1.43388),
        (-1.8096, 0.1738, 1.6968),  # 10
        (-4.2865, d7, None),
        (4.7993, 1.183, 1.43388),
        (-2.2501, 0.3364, 1.7552),
        (-3.2217, 0.232, None),
        (2.8114, 0.4639, 1.49782),  # 15
        (-45.7324, 0.0463, None),
        (1.2772, 0.6379, 1.6516),
        (1.914, 1.10895, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US4666256A/embodiment-2")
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
