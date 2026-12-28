"""US5530590A/embodiment-3: microscope objective, 13 elements, 2.817 mm, NA 1.15. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d4, d14
    1: (6.4791, 0.631, 0.429),
    2: (6.4791, 0.53, 0.53),
    3: (6.4791, 0.423, 0.637),
}


def rows(d4, d14):
    """Radius, thickness, index."""
    return [
        (6.8356, 3.9039, 1.61293),  # 1
        (-47.6226, 2.6069, 1.52944),
        (3.0767, 1.6302, None),
        (-3.6882, 4.4442, 1.53375),
        (5.4459, 4.5, 1.497),  # 5
        (-6.8265, d14, None),
        (-77.6162, 1.1, 1.6134),
        (7.2104, 5.9452, 1.43875),
        (-5.4928, 1.5923, 1.7865),
        (-16.2237, 0.3, None),  # 10
        (437.2302, 3.86, 1.56907),
        (-10.4605, 0.3, None),
        (9.5631, 5.39, 1.43875),
        (-16.598, 1.3, 1.6968),
        (7.1, 4.28, 1.43875),  # 15
        (-13.6513, d4, None),
        (4.9689, 2.54, 1.7865),
        (7.0408, 0.2, None),
        (2.6216, 3.2389, 1.50378),
        (INF, 0.21315, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5530590A/embodiment-3")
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
